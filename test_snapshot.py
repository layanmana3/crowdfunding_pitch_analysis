"""Offline consistency checks for the published data snapshot."""
import csv
import unittest
from collections import Counter
from pathlib import Path

DATA = Path(__file__).parent / "data" / "processed"


class Snapshot(unittest.TestCase):
    def test_platforms_and_annual_counts(self):
        sources, years = Counter(), Counter()
        with (DATA / "kickstarter_adjectives.csv").open(encoding="utf-8") as rows:
            for row in csv.DictReader(rows):
                sources[row["source"]] += 1
                years[int(float(row["launch_year"]))] += 1
        self.assertEqual(sources, {"kickstarter": 278628, "indiegogo": 61427})
        with (DATA / "yearly_adj_rates.csv").open() as rows:
            yearly = {int(float(r["launch_year"])): int(r["n_projects"]) for r in csv.DictReader(rows)}
        self.assertEqual(set(yearly), set(range(2014, 2026)))
        self.assertEqual(years, yearly)

    def test_published_figures(self):
        for i in range(1, 12):
            files = list((DATA.parents[1] / "figures").glob(f"fig{i}_*.png"))
            self.assertEqual(len(files), 1)
            self.assertEqual(files[0].read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
