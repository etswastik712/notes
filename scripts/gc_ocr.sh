#!/bin/sh
# OCR a scanned paper of the Global Circulation library:  sh scripts/gc_ocr.sh <basename without .pdf>   -> txt/<basename>.txt
B=/home/swastik/Documents/notes/earth-and-climate/climate/books/circulation-air-sea; W=$(mktemp -d)
F=$(ls "$B"/papers/"$1".pdf "$B"/textbooks/"$1".pdf 2>/dev/null | head -1)
pdftoppm -r 170 -gray -png "$F" "$W/p"
ls "$W"/p*.png | OMP_THREAD_LIMIT=1 xargs -P 6 -I{} tesseract {} {} --psm 1 >/dev/null 2>&1
for f in "$W"/p*.txt; do printf '\n[[pdf page %s]]\n' "$(basename "$f" .png.txt)"; cat "$f"; done > "$B/txt/$1.txt"; wc -w "$B/txt/$1.txt"
