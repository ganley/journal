import glob
import os
from rich.console import Console
from rich.markdown import Markdown
import string
import sys


DIR = f"{os.getenv('HOME')}/Documents/journals"
GLOB = "journal20*.md"

def get_journal_files() -> list[str]:
    return glob.glob(f"{DIR}/{GLOB}")

def read_entries(f) -> list[str]:
    entry = ""
    for line in f:
        # skip the blank line at the end of each entry
        # (which is visited at the beginning of the loop)
        if entry or line.strip():
            entry += line
        if line.strip() == "---":
            yield entry
            entry = ""

def build_index(files: list[str]) -> dict[str, list[tuple[str, str]]]:
    translator = str.maketrans('', '', string.punctuation)

    index = {}
    for file in files:
        with open(file) as f:
            for entry in read_entries(f):
                for word in entry.split():
                    word = word.lower().translate(translator)
                    if word not in index:
                        index[word] = []
                    index[word].append((file, entry))
    return index


if __name__ == "__main__":
    files = get_journal_files()
    index = build_index(files)
    query = sys.argv[1].lower()
    if query in index:
        console = Console()
        for _, entry in index[query]:
            print(entry)
            console.print(Markdown(entry))
