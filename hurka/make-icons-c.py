"""Writes the images in a folder as minidlna's icons.c. Run: python3 hurka/make-icons-c.py hurka > icons.c"""
import pathlib
import sys

FILES = {"png_sm": "sm.png", "png_lrg": "lrg.png", "jpeg_sm": "sm.jpg", "jpeg_lrg": "lrg.jpg"}

for name, file in FILES.items():
    data = pathlib.Path(sys.argv[1], file).read_bytes()
    print(f"unsigned char\n{name}[] =")
    for at in range(0, len(data), 24):
        print('  "' + "".join(f"\\x{byte:02x}" for byte in data[at : at + 24]) + '"')
    print("  ;\n")
