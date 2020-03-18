# Project journal for fp2md

Time to tidy this up and extend it a little.

I will stop supporting Python2.7, which is reaching its end of life.

I also need to fix a bug which cropped up when reusing some of the code in another project,
which I will support by creating some extra unit and e2e (end-to-end) tests.


## Saturday 24 August 2019

I'm not sure why I created a copy script rather than copying image files to the target direcory.

I will replace the script generation bu code that copies.

Before that I will set up some simpler tests with their associated maps.

## Monday 16 December 2019

Now forked from fm2md. This version will support `markua` and Python 3.7

I've outlined the [authoring process](../authoring.md) that this supports

### Tasks

1. Reverse-engineer a map from existing content.
    1. Export skeleton as text
    1. Manually add and enrich
1. Create a diff between a map and content,


## Thursday 19 December 2019

I need to get back to adding content.

I'll add reports showing missing or unexpected:

1. topics
1. local jpg, svg, png, py and sh files

jpg, svg and png should be in resources sub-directory 
py, sh files should be in code subdirectory
videos should be in ../videos directory

Tomorrow:

replace `depth` with `context` (text on nodes from route to branch) so I can more easily spot what's missing
spot links in mindmap but not in md text, and generate a structure map from the mind map.


## Saturday 21 December 2019

I've done a re-write which is much simpler and has more thorough tests.

There's a bit more to do.

## Monday 23 December 2019

Next, sort the file lists from Book.txt and the directory.

After that, check resource links.


## Saturday 28 December 2019

Back after Xmas.

Resources: priority is to look for image files cited in markdown and missing from the resources directory.

But first: symlink from `~/bin` to `map_diff.py`

## Sunday 08 March 2020

In a senior more-than-a-moment I forgot about this project and started work on linked-markdown-and-mindmap.

I did good work, and it needs to be merged back into this project.

The main innovation is the MindMap class which can add notes to an existing Freeplane map.

I also adopted the convention of prefixing test scripts with `test` which allows PyCharm to *discover* them; I will adopt the same convention here.


## Thursday 12 March 2020

More good work, and then a pause while I focused on Anastasia.

Now keen to turn this into some business value!

I need to fix image copying, and then reflect on priorities.


## Tuesday 17 March 2020

I am going to use this to create build documentation for Anastasia.

I'll start by working through relevant todo items.

### Done

1. TODO: move finding locations to ChapterWriter
    1. add methods add_image, add_code
        1. create methods
        1. comment out directory_config, filer in Author
    1. keep all knowledge of Markua in ChapterWriter and all knowledge of mindmap in Author


### Fridge

1. Handle web links

The code is working well enough that I made a wheel. 

I had to install wheel into the project's virtualenv.

I created the wheel using [this guide](https://packaging.python.org/tutorials/packaging-projects/#packaging-your-project).

I installed the wheel using this command:
 
 `pip3 install dist/fp2md_rareblog-0.0.1-py3-none-any.whl`
 
 ## Using pandoc
 
I'm going to experiment with using pandoc to *bookify* the converted map.
 

## Wednesday 18 March 2020

Lots working.

Next: add links for

1. markdown
    1. If link is not a new chapter, just append contents and copy images if necessary
    1. If link is a new chapter, I think the same approach is OK. Write a test!
1. code
1. video

