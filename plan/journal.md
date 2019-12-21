# Project journal for fp2md

Time to tidy this up and extend it a little.

I will stop supporting Python2.7, which is reaching its end of life.

I also need to fix a bug which cropped up when reusing some of the code in another project,
which I will support by creating some extra unit and e2e (end-to-end) tests.

The I'll get automated tests running on Travis and package the project up for PyPi.

## Saturday 24 August 2019

I'm not sure why I created a copy script rather than copying image files to the target direcory.

I will replace the script generation bu code that copies.

Before that I will set up some simpler tests with their associated maps.

## Monday 16 December 2019

Now forked from fm2md. This version will support `markua` and Python 3.7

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

There's a bit more to do; I'll finish it tomorrow or Monday.

