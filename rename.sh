#!/bin/bash
# run from inside the image folder
# For the current use it was in /data/scans/

mkdir -p renamed
i=1

ls *_page_*.jpg | sort -t_ -k1,1n -k4,4n | while read -r f; do
  printf -v new "%04d.jpg" "$i"
  mv -- "$f" "renamed/$new"
  i=$((i+1))
done
