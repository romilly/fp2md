#!/usr/bin/env bash
fp2md plan/$1.mm .
cd manuscript
pandoc -o $1.pdf -H ../disable_float.tex -V geometry:margin=1.5cm -V linkcolor:blue *.md

