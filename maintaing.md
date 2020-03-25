# Maintaining a book

**This is a work in progress**

If you have added or removed content, you can cross-check the manuscript and resources against the outline map by running `map_diff.py`.

The output will report any differences between the two, and will also highlight any resources that are cited in the text but not present in the resources directory.

Once work has started on the markdown contents you will not normally make changes to the original mindmap. It would be possible to create code to create a map from a manuscript but I have no need for this at present.

Once work on the contents have started there are tools to monitor progress and detect missing or redundant resources.

## Monitoring progress

Once you moved from outlining to writing mode you can use `burndown.py` to measure your progress.

