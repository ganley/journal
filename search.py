import glob
import os
from rich.console import Console
from rich.markdown import Markdown
import string
import sys
from typing import Generator


DIR = f"{os.getenv('HOME')}/Documents/journals"
GLOB = "journal20*.md"

def get_journal_files() -> list[str]:
    return glob.glob(f"{DIR}/{GLOB}")

def read_entries(f) -> Generator[str, None, None]:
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
    min_date = None
    max_date = None
    query = []

    for arg in sys.argv[1:]:
        if arg.startswith("-m=") or arg.startswith("--min-date="):
            min_date = arg.split("=")[1]
            print(f"Min date set to {min_date}", file=sys.stderr)
        elif arg.startswith("-x=") or arg.startswith("--max-date="):
            max_date = arg.split("=")[1]
            print(f"Max date set to {max_date}", file=sys.stderr)
        elif arg == "-h" or arg == "--help":
            print("Usage: search.py [options] <query>")
            print("Options:")
            print("  -m=DATE, --min-date=DATE    Minimum date (YYYY-MM-DD)")
            print("  -x=DATE, --max-date=DATE    Maximum date (YYYY-MM-DD)")
            print("  -h, --help                  Show this help message")
            sys.exit(0)
        else:
            query.append(arg)

    print(f"Searching for: {' '.join(query) if query else '(all entries)'}", file=sys.stderr)

    files = get_journal_files()
    index = build_index(files)
    results: set[str] = set()
    if query:
        if query[0] in index:
            results = set(entry for _, entry in index[query[0]])
        else:
            print("No results found.")
            sys.exit(1)

        # multiple query terms are ANDed together
        for q in query[1:]:
            if q in index:
                results = results.intersection(set(entry for _, entry in index[q]))
    else:
        results = set(entry for entries in index.values() for _, entry in entries)

    # this could be more efficient but unnecessarily so for small data sets
    for entry in sorted(results, key=lambda e: e.splitlines()[0].strip().split()[2]):
        entry_date = entry.splitlines()[0].strip().split()[2]

        if (min_date and entry_date < min_date) or (max_date and entry_date > max_date):
            #print("Filtered out entry dated", entry_date, file=sys.stderr)
            pass
        else:
            console = Console()
            console.print(Markdown(entry))
