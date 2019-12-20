#! /usr/bin/env python3
import os
import shutil
from abc import ABC, abstractmethod
from io import StringIO
from sys import argv
from typing import List

from html2text import HTML2Text
from lxml import etree


def read_file(name):
    with open(name) as inp:
        result = inp.read()
    return result


class FileWriter:
    def __init__(self, target_dir):
        self.target_dir = target_dir
        self.current_chapter = StringIO()
        self.chapters = []

    def write(self, text):
        self.current_chapter.write(text)

    def chapter(self):
        chapter = self.current_chapter.getvalue()
        self.current_chapter.close()
        if len(chapter):
            self.chapters.append(chapter)
        self.current_chapter = StringIO()

    def create_publication_directories(self):
        image_dir = os.path.join(self.target_dir, 'manuscript', 'images')
        if not os.path.exists(image_dir):
            os.makedirs(image_dir)

    def write_chapters(self):
        for number, chapter in enumerate(self.chapters):
            with open(os.path.join(self.target_dir, 'manuscript', 'Chapter%d.md' % number),
                      'w', encoding='utf8') as ofile:
                ofile.write(chapter)
        with open(os.path.join(self.target_dir, 'manuscript', 'Book.txt'), 'w') as ofile:
            for i in range(len(self.chapters)):
                ofile.write('Chapter%d.md\n' % i)

    def close(self):
        self.create_publication_directories()
        self.write_chapters()


class Link:
    def __init__(self, link_text: str, title: str = ''):
        self.link_text = link_text
        self.title = title


class MapFormatter(ABC):
    def __init__(self):
        self.link_handler = NullHandler(self)

    @abstractmethod
    def append_heading(self, text: str, context: List[str]) -> None:
        pass

    @abstractmethod
    def append_text(self, text: str, context: List[str] = None) -> None:
        pass

    @abstractmethod
    def chapter(self):
        pass

    def add_link(self, link_path, context: List[str], width=100, image_title='', alignment=None):
        # TODO: add width, image_title, alignment to link
        self.link_handler.handle(Link(link_path), context)

    @abstractmethod
    def close(self):
        pass

    @abstractmethod
    def add_http_link(self, link: Link, context: List[str]):
        pass

    @abstractmethod
    def add_image(self, link, context: List[str]):
        pass

    def add_code(self, link, context: List[str]):
        pass

    def add_video(self, link, context: List[str]):
        pass


class BranchListingFormatter(MapFormatter):
    def __init__(self):
        MapFormatter.__init__(self)
        self.link_handler = HttpLinkHandler(self)
        VideoHandler(self).after(CodeHandler(self)).after(ImageHandler(self)).after(self.link_handler)
        self._branches = []
        self._images = []
        self._code = []
        self._videos = []

    def add_code(self, link: Link, context: List[str]):
        self._code.append(link.link_text)

    def add_image(self, link: Link, context: List[str]):
        self._images.append(link.link_text)

    def add_video(self, link: Link, context: List[str]):
        self._videos.append(link.link_text)

    def images(self):
        return self._images

    def code(self):
        return self._code

    def videos(self):
        return self._videos

    def append_heading(self, text: str, context: List[str]) -> None:
        self._branches.append('%s %s' % ((1+len(context)) * '#', text))

    def add_http_link(self, link: Link, context: List[str]):
        return

    def close(self):
        pass

    def append_text(self, text: str, context: List[str] = None) -> None:
        pass

    def chapter(self):
        pass

    def branches(self):
        return self._branches


class LinkHandler(ABC):
    def __init__(self, formatter: MapFormatter):
        self._next_handler = None
        self.formatter = formatter

    def next_handler(self, handler: 'LinkHandler'):
        self._next_handler = handler

    def after(self, handler: 'LinkHandler'):
        handler.next_handler(self)
        return handler

    def handle(self, link: Link, context: List[str]):
        if self.can_handle(link):
            self.format(link, context)
        else:
            self.pass_the_buck(link, context)

    def can_handle(self, link: Link):
        return False

    @abstractmethod
    def format(self, link: Link, context: List[str]):
        pass

    def pass_the_buck(self, link: Link, context: List[str]):
        if self._next_handler is None:
            raise ValueError('cannot handle link %s' % link.link_text)
        self._next_handler.handle(link, context)


class NullHandler(LinkHandler):
    def format(self, link, context: List[str]):
        pass

    def can_handle(self, link: Link):
        return True


class HttpLinkHandler(LinkHandler):
    def format(self, link, context: List[str]):
        self.formatter.add_http_link(link, context)

    def can_handle(self, link: Link):
        text = link.link_text
        return text.startswith('http://') or text.startswith('https://')


class ImageHandler(LinkHandler):
    def format(self, link: Link, context: List[str]):
        self.formatter.add_image(link, context)

    def can_handle(self, link: Link):
        _, extension = os.path.splitext(link.link_text)
        return extension in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg']


class CodeHandler(LinkHandler):
    def format(self, link: Link, context: List[str]):
        self.formatter.add_code(link, context)

    def can_handle(self, link: Link):
        _, extension = os.path.splitext(link.link_text)
        return extension in ['.py', '.sh']


class VideoHandler(LinkHandler):

    def format(self, link: Link, context: List[str]):
        self.formatter.add_video(link, context)

    def can_handle(self, link: Link):
        _, extension = os.path.splitext(link.link_text)
        return extension == '.mp4'


class LeanpubFormatter(MapFormatter):
    def __init__(self, target_dir, writer=None):
        MapFormatter.__init__(self)
        self.target_dir = target_dir
        self.link_handler = HttpLinkHandler(self)
        VideoHandler(self).after(CodeHandler(self)).after(ImageHandler(self)).after(self.link_handler)
        # self.link_handler.before(ImageHandler(self)).before(CodeHandler(self)).before(VideoHandler(self))
        if writer is None:
            self.writer = FileWriter(target_dir)
        else:
            self.writer = writer
        self.image_dir = 'images/'
        self.relative_dir = os.path.join(target_dir, 'manuscript', 'images')

    def add_image(self, link, context: List[str]):
        curent_image_path = link.link_text
        image_file_name = os.path.split(curent_image_path)[1]
        target_image_path = os.path.join(self.target_dir, 'manuscript', 'images', image_file_name)
        self.writer.write('\n![%s](%s)\n\n' % (link.title, target_image_path))
        if target_image_path != curent_image_path:
            shutil.copy(curent_image_path, target_image_path)

    def add_http_link(self, link: Link, context: List[str]):
        self.append_text('[](%s)' % link.link_text, context)

    def append_heading(self, text: str, context: List[str]):
        self.writer.write('\n\n%s %s\n\n' % ((1+len(context)) * '#', text))

    def append_text(self, text, context: List[str] = None):
        self.writer.write(text)

    def chapter(self):
        self.writer.chapter()

    def add_link(self, link_path, context: List[str], width=100, image_title='', alignment=None):
        self.link_handler.handle(Link(link_path), context)

    def close(self):
        self.writer.close()


class Converter:
    def __init__(self, path_to_map: str,  formatter: MapFormatter):
        self.map_xml = read_file(path_to_map)
        self.formatter = formatter
        self.html_converter = HTML2Text(out=self.formatter.append_text)

        fm = etree.XML(self.map_xml)
        root = fm.find('node')
        for node in root:
            self.chapter()
            self.convert_node(node)
        self.chapter()
        self.formatter.close()

    def convert_node_contents(self, context: List[str], node):
        if node.get('TEXT'):
            self.formatter.append_heading(node.get('TEXT'), context)
        if node.get('LINK'):
            width = self.get_attribute(node, 'width')
            title = self.get_attribute(node, 'title')
            self.formatter.add_link(node.get('LINK'), context, width, title)  # TODO: add title (caption)
        self.convert_html_in(node, context)

    def convert_node(self, node, context=None):
        context = context or []
        icons = node.findall('icon')
        if len(icons):
            for icon in icons:
                if icon.get('BUILTIN') == 'gohome':
                    self.formatter.append_text('\n\n{frontmatter}', context)
                if icon.get('BUILTIN') == 'pencil':
                    self.formatter.append_text('\n\n{mainmatter}', context)
        self.convert_node_contents(context, node)
        if len(node):
            for child in node:
                text = child.get('TEXT') or ''
                self.convert_node(child, context.append(text))

    def convert_html_in(self, node, context):
        rich_content = node.find('richcontent')
        if rich_content is not None and len(rich_content):
            html = rich_content.find('html')
            html_text = etree.tostring(html).decode('utf-8')
            self.html_converter.handle(html_text)

    def chapter(self):
        self.formatter.chapter()

    def get_attribute(self, node, name):
        attributes = node.xpath('attribute[@NAME="%s"]' % name)
        if len(attributes) == 0:
            return None
        return attributes[0].get('VALUE')


def convert(path_to_map, target_dir=None, formatter=None):
    if target_dir is None:
        target_dir = os.path.split(path_to_map)[0]
    if formatter is None:
        formatter = LeanpubFormatter(target_dir)
    Converter(path_to_map, formatter)


if __name__ == '__main__':
    if len(argv) < 2 or len(argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    path = argv[1]
    if len(argv) > 2:
        targetDir = argv[2]
    else:
        targetDir = None
    convert(path, targetDir)
