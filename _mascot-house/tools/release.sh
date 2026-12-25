#!/bin/zsh
# zsh tools/release.sh <folder>  ->  only what the page needs, for the live site
set -e; cd ${0:a:h}/..; O=$1; mkdir -p $O/models
cp index.html house.css app.js below.js kit.js cast.js $O/; cp -R lib fonts img $O/
cp -R models/l models/s models/places.json models/*.webp $O/models/
for p in shell attic bedroom bathroom study kitchen living garden; do cp models/$p.glb $O/models/; done
