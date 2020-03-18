#!/usr/bin/env bash
fp2md plan/$1.mm .
cd manuscript
pandoc -o $1.pdf *.md

