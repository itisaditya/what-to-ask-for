#!/bin/bash
# usage: bq.sh  "file.py name[:b] ..." ... ; renders one after another
cd ./art
for j in "$@"; do echo "== $j"; F=${F:-1} python3 $j 2>&1 | grep -E "^[a-z0-9]+_[ab] |ERR|Error|line " ; done; echo ALLDONE
