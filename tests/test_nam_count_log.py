"""The NAM count log says why the number of NAM records changed, every time it did."""

import csv
from pathlib import Path

REPO = Path(__file__).parent.parent
LOG = REPO / "nam-count-log.tsv"
CHANGES = {"added", "removed", "merged", "split"}


def rows():
    with open(LOG, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_every_row_says_what_changed_and_why():
    """Each row has a date, a known kind of change, a reason and a reference."""
    for row in rows():
        assert row["date"] and row["reason"] and row["reference"], row
        assert row["change"] in CHANGES, row


def test_counts_follow_from_the_rows():
    """Each row's count is the count before it, plus what it added, minus what it removed."""
    count = 0
    for row in rows():
        count += int(row["added"]) - int(row["removed"])
        assert int(row["count_after"]) == count, row


def test_log_ends_at_the_number_of_records():
    """A change to how many records nams/ holds needs a row in the log."""
    records = len(list((REPO / "nams").glob("*.yaml")))
    logged = int(rows()[-1]["count_after"])
    assert logged == records, (
        f"nams/ holds {records} records but nam-count-log.tsv ends at {logged}. "
        "Add a row saying what was added, removed, merged or split, and why."
    )
