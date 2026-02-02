#!/bin/bash
OUTPUT_DIR="/home/sillypperscom/.openclaw/workspace/gym_stickers"
mkdir -p "$OUTPUT_DIR"

while read -r name url; do
    echo "Processing $name..."
    # Download
    curl -s -L "$url" -o "temp_$name.jpg"
    
    # Process with ImageMagick (convert or magick depending on version)
    # Resize to 1000x1000 and force 1:1 aspect ratio with padding/filling
    # If the user wants 1:1 ratio, we can use -resize and -extent
    if command -v magick >/dev/null 2>&1; then
        magick "temp_$name.jpg" -resize 1000x1000^ -gravity center -extent 1000x1000 "$OUTPUT_DIR/$name.jpg"
    elif command -v convert >/dev/null 2>&1; then
        convert "temp_$name.jpg" -resize 1000x1000^ -gravity center -extent 1000x1000 "$OUTPUT_DIR/$name.jpg"
    else
        echo "Error: ImageMagick not found."
        exit 1
    fi
    
    rm "temp_$name.jpg"
done < stickers_data.txt
