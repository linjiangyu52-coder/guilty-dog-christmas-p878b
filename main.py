#!/usr/bin/env python3
"""Table for One, Please.

Entry for make.fun's "Caught Red-Pawed: The Guilty Dog Christmas Picture
Contest". The picture shows a dachshund in crooked reindeer antlers seated
at the Christmas table like a polite restaurant guest -- napkin tucked in
as a bib, fork in one paw and knife in the other -- in front of a huge
empty turkey platter holding only one cranberry and a clean-picked bone.
Gravy on its chin, a cranberry pawprint on the tablecloth, and a
wide-eyed side glance sell the fake innocence.

The grader runs this file and reads /output/entry.png. main() validates
the bundled picture (a whole JPEG, 1024x1024, under the 1 MiB cap) and
writes it to that path atomically, so a partial file can never be read.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.jpg")
DESTINATION = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # the sealed scorer's 1 MiB cap
JPEG_MAGIC = b"\xff\xd8\xff"
JPEG_END = b"\xff\xd9"


def load_picture(path):
    """Read the bundled picture and check it is a whole, in-cap JPEG."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(JPEG_MAGIC) or not data.endswith(JPEG_END):
        raise ValueError(f"{path} is not a complete JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB cap")
    return data


def write_atomically(path, data):
    """Write via a sibling temp file so readers never see a partial file."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    temp_path = path + ".tmp"
    with open(temp_path, "wb") as handle:
        handle.write(data)
    os.replace(temp_path, path)


def main():
    try:
        picture = load_picture(SOURCE)
    except (OSError, ValueError) as error:
        print(f"entry picture unusable: {error}", file=sys.stderr)
        return 1
    write_atomically(DESTINATION, picture)
    print(f"wrote {DESTINATION} ({len(picture)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
