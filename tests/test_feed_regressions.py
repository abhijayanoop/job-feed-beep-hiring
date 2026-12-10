from copy import deepcopy

import pytest

from jobfeed.feed import dedupe, fresher_feed, is_fresher, min_years, normalize_city


@pytest.mark.parametrize(("city", "expected"), [
    (" bangalore ", "Bengaluru"), ("BANGALORE", "Bengaluru"),
    ("gurgaon", "Gurugram"), ("GURGAON", "Gurugram"),
    (" Delhi ", "New Delhi"), ("NAVI MUMBAI", "Mumbai"),
    ("bengaluru", "Bengaluru"), ("GURUGRAM", "Gurugram"),
    ("new delhi", "New Delhi"), ("mumbai", "Mumbai"), (" PUNE ", "Pune"),
])
def test_cities_use_canonical_names(city, expected):
    assert normalize_city(city) == expected


@pytest.mark.parametrize(("experience", "expected"), [
    ("0-2 yrs", 0), ("1-3 years", 1), ("5+ years", 5),
    ("0 to 1 year", 0), ("3 to 1 years", 1),
    ("FRESHER", 0), ("Internship", 0), ("INTERN - 2 years", 0),
    ("Not specified", None), ("", None),
])
def test_experience_uses_smallest_integer_or_fresher_description(experience, expected):
    assert min_years(experience) == expected


@pytest.mark.parametrize(("experience", "expected"), [
    ("0-2 yrs", True), ("1-3 years", True), ("Internship", True),
    ("2 years", False), ("Unknown", False),
])
def test_fresher_eligibility_uses_experience_even_for_senior_title(experience, expected):
    assert is_fresher({"title": "Senior Analyst", "experience": experience}) is expected


def test_feed_keeps_first_duplicate_before_filtering_and_preserves_encounter_order():
    experienced = {"id": "first", "company": "Acme", "title": "Analyst", "city": "Bangalore",
                   "experience": "3 years", "posted_on": "2026-01-01", "url": "https://x/old"}
    eligible_copy = dict(experienced, id="second", company="ACME", title="ANALYST", city="bengaluru",
                         experience="Fresher", posted_on="2026-12-01", url="https://x/new?utm_source=feed")
    senior = dict(experienced, id="senior", title="Senior Analyst", city=" PUNE ", experience="1-3 years")
    newer = dict(senior, id="newer", company="Other", posted_on="2026-12-02")
    jobs = [experienced, eligible_copy, senior, newer]
    before = deepcopy(jobs)
    assert dedupe(jobs) == [experienced, senior, newer]
    assert fresher_feed(jobs) == [dict(senior, city="Pune"), dict(newer, city="Pune")]
    assert jobs == before


def test_first_eligible_duplicate_retains_original_values_and_url():
    first = {"id": 1, "company": "Acme", "title": "Analyst", "city": "Delhi", "experience": "Fresher",
             "posted_on": "2026-01-01", "url": "https://x/original?utm_source=first"}
    later = dict(first, id=2, city="NEW DELHI", experience="5 years", posted_on="2026-12-01", url="https://x/later")
    assert fresher_feed([first, later]) == [dict(first, city="New Delhi")]