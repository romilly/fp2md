import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

# TODO: remove irrelevant material from the package
# TODO: separate main requirements, dev requirements
setuptools.setup(
    name="fp2md-rareblog",
    version="0.1.0",
    author="Romilly Cocking",
    author_email="romilly.cocking@gmail.com",
    description="Convert Freeplane mindmap files to Markdown",
    long_description=long_description,
    long_description_content_type="text/markdown",
    package_dir="src",
    url="https://github.com/romilly/fp2md",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)