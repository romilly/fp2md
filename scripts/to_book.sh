#!/usr/bin/env bash
fp2md plan/$1.mm .
cd manuscript
#  landscape - not needed! -V geometry:"paperwidth=297mm, paperheight=210mm, margin=24pt"
pandoc -o $1.pdf  -V linkcolor:blue *.md

