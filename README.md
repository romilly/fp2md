fp2md
=====

Freeplane to Markua Converter in Python.

This is a simple tool that converts a Freeplane mind map to [Markua](markua.pdf) format.

This is the proprietary RAREkits version to help speed up the development of e-books and courses for publication on LeanPub.

The script expects to be called with the path to the mind map as its first argument.
It will create manuscript and image directories in the same directory as the mind map,
and will create Book.txt, Sample.txt and a chapter for each top-level branch of the mind map.

It also creates a script called copy-images.sh in the same directory
as the mind map. Run that script to copy all required external images into the images directory.


1. Use a mind map to organise content
    1. Branches for Chapter, Topic, Sub-topic
        1. Chapters include FrontMatter and Appendices
        1. Title, attribute for target wc.
    1. Topic or Sub-topic  branch may contain a link to images (png, svg etc), code (.sh, .py), videos (.mp4)
        1. Its text, if any, will then be taken as a caption.
        1. If it's a link to an image it may have width and height attributes.
    1. A chapter may have annotations indicated by Icons:
        1. First Chapter may have a Home Icon which marks it as frontmatter. 
        1. Normal content (no icon)
        1. Sample and Main book (tick icon)
        1. Sample only (cross icon)
        1. Stars for quality
        1. ? for review

1. Regenerate map from content
1. Code to cross-check actual content against map
    1. Items on map but not in book
    1. Items in book but not on map
1. Generate csv fom map to show % complete, quality index, w/c by sub-topic
1. [agate](https://agate.readthedocs.io/en/1.6.1/) code to calc totals and averages, show plot summary
    

## Issues

Add script to list goals branch for all projects.


## How to build

```
chmod +x ./convert-map-to-blog.py
sudo apt-get install python3-pip
sudo apt-get install python-virtualenv
virtualenv --python python2 ~/pyenv2
#virtualenv --python python3 ~/pyenv3
source ~/pyenv2/bin/activate
pip install html2text
pip install lxml
./convert-map-to-blog.py <file.md>
```