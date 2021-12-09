import os

from filing.filers import Filer


class BookStructure:
    MANUSCRIPT = 'manuscript'
    RESOURCES = 'resources'
    IMAGES = os.path.join(RESOURCES, 'images')
    CODE = os.path.join(RESOURCES, 'code')

    def __init__(self, filer: Filer):
        self.filer = filer

    def file_document(self, file_name: str, text: str):
        path = os.path.join(self.MANUSCRIPT, file_name)
        self.filer.file(path, text)

    def image_path(self, target_file_name):
        return os.path.join(self.MANUSCRIPT, self.IMAGES,target_file_name)

    def relative_image_location(self, link_text):
        return os.path.join(self.IMAGES,
                            os.path.basename(link_text))

    def target_directory(self):
        return self.filer.target_directory

    def dirs(self):
        return list(os.path.join(self.MANUSCRIPT, directory) for directory in [self.RESOURCES, self.IMAGES, self.CODE])
