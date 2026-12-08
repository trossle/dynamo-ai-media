#!/bin/bash
# finish.sh <dir> <vo mp3> <out mp4>
set -e; D=$1
cd $D && rm -f scene*.mp4 && python3 -c "import sys;sys.path.insert(0,'/home/claude');from storylib import *;render('$D');music('$D')" && bash /home/claude/vomix.sh $D $2 $3
