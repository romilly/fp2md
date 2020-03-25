import os
import shutil
from abc import ABC, abstractmethod
from os.path import normpath


class DirectoryConfig:
    def __init__(self, target_directory: str, manuscript='manuscript', resources='resources', images='images', code='code',):
        self.target_directory = target_directory
        self.manuscript = manuscript
        self.resources = resources
        self.images = images
        self.code = code
        self.images = os.path.join(self.resources, self.images)
        self.code = os.path.join(self.resources, self.code)

    def locate(self, directory, relative_to_manuscript = True, file_name = None):
        paths = [] if relative_to_manuscript else [self.manuscript]
        paths += [directory]
        if file_name:
            paths += [file_name]
        return os.path.join(*paths)

    def create_dirs(self, filer: 'Filer'):
        for directory in self.resources, self.images, self.code:
            directory = self.locate(directory, relative_to_manuscript=False)
            filer.create_dirs(directory)


class Filer(ABC):

    def __init__(self, directory_config: DirectoryConfig):
        self.directory_config = directory_config

    @abstractmethod
    def file(self, file_name: str, text: str):
        pass

    @abstractmethod
    def copy_file(self, source_path, target_file_name):
        pass

    def create_dirs(self, local_path):
        pass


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
    def __init__(self, directory_config: DirectoryConfig):
        Filer.__init__(self, directory_config)
        self._contents = {}

    def file(self, file_name, contents: str):
        self._contents[file_name] = contents

    def contents(self):
        return self._contents

    def copy_file(self, source_path, target_file_name):
        self._contents[target_file_name] = self._contents[source_path]


