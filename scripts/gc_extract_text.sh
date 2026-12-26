#!/bin/sh
# Extract text of every downloaded PDF of the Global Circulation library into txt/ (skips finished ones).
B=/home/swastik/Documents/notes/earth-and-climate/climate/books/circulation-air-sea
mkdir -p "$B/txt"
find "$B/textbooks" "$B/lectures" "$B/reports" "$B/papers" -maxdepth 1 -name '*.pdf' -print0 | xargs -0 -P 6 -I{} sh -c 'o="$1/txt/$(basename "$2" .pdf).txt"; [ -s "$o" ] || pdftotext -layout "$2" "$o"' _ "$B" {}
