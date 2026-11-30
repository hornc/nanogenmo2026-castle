#!/bin/bash

echo "Downloading source txt from archive.org..."
wget -nc https://archive.org/download/castle01kafk/castle01kafk_djvu.txt
echo "Truncating to castle.txt..."
tail -n+466 castle01kafk_djvu.txt | head -n11256 | tr -d '\n' | sed 's/¬ //g' > castle.txt

echo Generating 258 x 194 word grid ...
echo "<html><head><title>Fullscreen Castle</title></head><body><h1>Castle 4:3 50k</h1><pre>" > output.html

./fullscreencastle.py >> output.html

echo "</pre></body></html>" >> output.html

echo Done, unless something went wrong.
