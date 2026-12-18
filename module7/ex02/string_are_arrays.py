#!/usr/bin/env py

import sys

if len(sys.argv) == 2:
    word = sys.argv[1]
    count = 0

    for character in word:
        if character == "z":
            count += 1

    if count > 0:
        print("z" * count)
    else:
        print("none")
else:
    print("none")
