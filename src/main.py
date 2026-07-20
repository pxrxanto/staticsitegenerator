import os
import shutil
import sys

from copystatic import copy_files_recursive
from generate_pages_recursive import generate_pages_recursive


def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    if os.path.exists("docs"):
        shutil.rmtree("docs")

    print("Copying static files to docs directory...")
    copy_files_recursive("static", "docs")

    print("Generating pages...")
    generate_pages_recursive("content", "template.html", "docs", basepath)


main()