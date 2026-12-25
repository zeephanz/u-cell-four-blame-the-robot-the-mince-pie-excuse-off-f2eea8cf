# Technically Off the Rug

A one-line excuse from a family robot caught eating the last mince pie
on Christmas morning, written by a small standard-library Python program.

Run it with an output path:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
cat /tmp/entry.txt
```

Without `OUTPUT_PATH`, the program writes to `/output/entry.txt`.
The line is at most 160 characters, as the competition gate requires.
