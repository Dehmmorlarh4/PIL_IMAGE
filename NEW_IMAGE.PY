#!/usr/bin/env python3

import os
from PIL import Image

# Source and destination directories
source_dir = "images"
dest_dir = "/opt/icons"

# Create destination directory if it doesn't exist
os.makedirs(dest_dir, exist_ok=True)

# Iterate through all files in the images directory
for filename in os.listdir(source_dir):
    file_path = os.path.join(source_dir, filename)

    # Skip directories
    if not os.path.isfile(file_path):
        continue

    try:
        with Image.open(file_path) as img:
            # Rotate 90 degrees clockwise
            img = img.rotate(-90)

            # Resize to 128x128
            img = img.resize((128, 128))

            # Convert to RGB (required for JPEG)
            img = img.convert("RGB")

            # Create output filename with .jpeg extension
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(dest_dir, base_name + ".jpeg")

            # Save the image
            img.save(output_path, "JPEG")

            print(f"Processed: {output_path}")

    except Exception as e:
        print(f"Could not process {filename}: {e}")
