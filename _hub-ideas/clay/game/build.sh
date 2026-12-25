# build.sh <res> <samples> <worlds...>: bakes one world at a time into ./out, then puts it in the page folder given by PAGE
H=$(cd "$(dirname "$0")" && pwd); cd "$H"; mkdir -p out/models
for i in ${@:3}; do rm -f out/w$i.glb; ONE=$i /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P clay.py -- bake "$H/out" $1 $2 > out/log$i.txt 2>&1; echo "== $i"; grep -E "Error|line [0-9]|TRIS|BAKED2|DONE" out/log$i.txt; [ -f out/w$i.glb ] || exit 1; done
(cd out && node ../../fill_seams.js "$H/out" ${@:3}); [ -n "$PAGE" ] && for i in ${@:3}; do cp out/w$i.glb out/models/w$i.webp "$PAGE/models/"; done
