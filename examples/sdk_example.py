"""CourtListener scraper API: DataGuru Python SDK example.

Runs DataGuru's CourtListener APIs and prints the JSON they return:
  - CourtListener Opinion Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py courtlistener-opinion-search
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def courtlistener_opinion_search(dg):
    """CourtListener Opinion Search: Search CourtListener court opinions by keyword, court, judge, case name or filing date and get up to 20 of the newest matches with case names, courts, filing dates, text excerpts and links."""
    return dg.call(
        "courtlistener-opinion-search",
        query="antitrust",
    )


EXAMPLES = {
    "courtlistener-opinion-search": courtlistener_opinion_search,
}
DEFAULT = ['courtlistener-opinion-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
