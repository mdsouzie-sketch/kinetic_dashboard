"""Athlete name lists for the ingest scripts, kept out of git in kb_names.json."""
import json
import os
import sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb_names.json")


def load(script):
    # Fail loudly: empty lists would import athletes who must be excluded.
    if not os.path.exists(PATH):
        sys.exit("kb_names.json is missing. Restore it next to this script before importing.")
    with open(PATH, encoding="utf-8") as fh:
        return json.load(fh)[script]
