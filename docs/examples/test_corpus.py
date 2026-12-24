"""Every corpus file is accepted or rejected as its bucket promises."""
import os
import subprocess
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent       # this file is in tests/

# Files the tool under test cannot read yet. They belong here, not in the corpus.
KNOWN_GAPS = {"lexical/operators.pss"}


def find_corpus():
    places = [REPO / "packages" / "pss-corpus", REPO.parent / "pss-corpus"]
    if os.environ.get("PSS_CORPUS"):
        places.insert(0, Path(os.environ["PSS_CORPUS"]))
    for place in places:
        if (place / "manifest.toml").is_file():
            return place
    raise RuntimeError("no pss-corpus: run `ivpm update`, or set PSS_CORPUS")


CORPUS = find_corpus()
BUCKETS = tomllib.loads((CORPUS / "manifest.toml").read_text())["bucket"]
FILES = sorted((CORPUS / "curated").rglob("*.pss"))


@pytest.mark.parametrize("path", FILES, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_syntax(path, request):
    if f"{path.parent.name}/{path.name}" in KNOWN_GAPS:
        request.applymarker(pytest.mark.xfail(strict=True))
    run = subprocess.run(["pssparser", "--syntax-only", str(path)], capture_output=True)
    assert run.returncode in (0, 1)                  # never a crash
    assert (run.returncode == 0) == BUCKETS[path.parent.name]["parses"]
