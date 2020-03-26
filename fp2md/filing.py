import os
import shutil
from abc import ABC, abstractmethod
from os.path import normpath


class DirectoryConfig:
    MANUSCRIPT = 'manuscript'
    RESOURCES = 'resources'
    IMAGES = os.path.join(RESOURCES, 'images')
    CODE = os.path.join(RESOURCES, 'code')

    def __init__(self, target_directory: str):
        self.target_directory = target_directory

    def locate(self, directory, file_name):
        paths = [directory, file_name]
        return os.path.join(*paths)

    def locate_relative(self, directory, file_name):
        paths = [self.MANUSCRIPT]
        paths += [directory]
        if file_name:
            paths += [file_name]
        return os.path.join(*paths)


    def create_dirs(self, filer: 'Filer'):
        for directory in self.RESOURCES, self.IMAGES, self.CODE:
            filer.create_dirs(os.path.join(self.MANUSCRIPT, directory))


class Filer(ABC):

    def __init__(self, directory_config: DirectoryConfig):
        self.directory_config = directory_config

    @abstractmethod
    def file(self, file_name: str, text: str):
        pass

    @abstractmethod
    def copy_file(self, source_path: str, target_file_name: str):
        pass

    @abstractmethod
    def create_dirs(self, local_path):
        pass


class BookFiler(Filer):
    MANUSCRIPT = 'manuscript'
    RESOURCES = 'resources'
    IMAGES = os.path.join(RESOURCES, 'images')
    CODE = os.path.join(RESOURCES, 'code')

    def __init__(self, filer: Filer, directory_config: DirectoryConfig):
        Filer.__init__(self, directory_config)
        self.filer = filer

    def file(self, file_name: str, text: str):
        self.filer.file(file_name, text)

    def copy_file(self, source_path: str, target_file_name: str):
        self.filer.copy_file(source_path, target_file_name)

    def create_dirs(self, local_path):
        self.filer.create_dirs(local_path)


class FSFiler(Filer):
    def __init__(self, directory_config: DirectoryConfig):
        Filer.__init__(self, directory_config)

    def copy_file(self, source_path, target_file_name):
        target_path = normpath(self.target_file(target_file_name))
        source_path = normpath(source_path)
        if source_path == target_path:
            return
        shutil.copyfile(source_path, target_path)

    def create_dirs(self, local_path):
        os.makedirs(os.path.join(self.directory_config.target_directory, local_path), exist_ok=True)

    def file(self, file_name: str, text: str):
        path = self.target_file(file_name)
        with open(path, 'w') as md:
            md.write(text)

    def target_file(self, file_name):
        path = os.path.join(self.directory_config.target_directory, file_name)
        return path


class MockFiler(Filer):
    def create_dirs(self, local_path):
        pass

    def __init__(self, directory_config: DirectoryConfig):
        Filer.__init__(self, directory_config)
        self._contents = {}

    def file(self, file_name, contents: str):
        self._contents[file_name] = contents

    def contents(self):
        return self._contents

    def copy_file(self, source_path, target_file_name):
        self._contents[target_file_name] = self._contents[source_path]


