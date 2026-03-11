#!/usr/bin/env python3
import os
import png
import math
import time

print("PNG optimizer")
directory = input("Type the directory that you want optimized:\n")
directory = os.path.join(os.getcwd(), os.path.normpath(directory))

for root, subfolders, files in os.walk(directory):
    print(files)
    for filename in files:
        if filename.lower().endswith('.png'):
            inputfile = os.path.join(root, filename)
            print("PNG found!", inputfile)

            # PyPNG requires a binary file
            with open(inputfile, "rb") as pngfile:
                # reader = png.Reader(filename=pngfile)
                # width, height, rows, info = reader.read()

                # Convert to RGB8
                rgb_reader = png.Reader(file=open(inputfile, "rb"))
                try:
                    width, height, pixels, info = rgb_reader.asRGBA8()
                except png.Error:
                    continue

                grayscale = info.get('greyscale', False)
                alpha = info.get('alpha', False)
                print("RGB8A data loaded")
                print(inputfile, alpha)

                if not grayscale:
                    # Convert pixel rows into palette indices
                    palette = []
                    px_map = []

                    pixel_rows = list(pixels)
                    
                    for row in pixel_rows:
                        # print(row, len(row))
                        mapped_row = []
                        for x in range(width):
                            if alpha:
                                rgba = (row[x*4], row[x*4+1], row[x*4+2], row[x*4+3])
                                if rgba not in palette:
                                    palette.append(rgba)
                                mapped_row.append(palette.index(rgba))
                            else:
                                rgb = (row[x*3], row[x*3+1], row[x*3+2])
                                if rgb not in palette:
                                    palette.append(rgb)
                                mapped_row.append(palette.index(rgb))
                        px_map.append(mapped_row)

                    # Optional debug output
                    with open("pngout.txt", "w") as txt:
                        txt.write("{} {}".format(palette, px_map))

                    # Prepare output folder
                    pathsplit = os.path.split(inputfile)
                    outdir = os.path.join(pathsplit[0], 'output')
                    os.makedirs(outdir, exist_ok=True)

                    outputfile = os.path.join(outdir, pathsplit[1])
                    print("Writing to: {}".format(outputfile))

                    with open(outputfile, "wb") as pngoutfile:
                        colorcount = len(palette)

                        # Compute optimal bitdepth
                        bitdepth = math.ceil(math.log(colorcount, 2))
                        bitdepth = int(bitdepth)

                        # Round bitdepth to next power of 2 if necessary
                        if bitdepth & (bitdepth - 1) != 0:
                            bitdepth = 2 ** math.ceil(math.log(bitdepth, 2))

                        print("Colors: {}".format(colorcount))
                        print("Palette:", palette)
                        print("Bitdepth: {}".format(bitdepth))

                        try:
                            writer = png.Writer(
                                width,
                                height,
                                greyscale=False,
                                compression=9,
                                palette=palette,
                                bitdepth=bitdepth
                            )
                            writer.write(pngoutfile, px_map)

                        except Exception as e:
                            print("Exception:", e)
                            continue
                    time.sleep(2)
