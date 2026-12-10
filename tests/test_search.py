from jobfeed.feed import search


def test_search_defaults_to_freshers_and_sorts_newest_first():
    jobs = [
        {"id": "old", "company": "A", "title": "Senior Analyst", "city": "pune", "experience": "1-3 years", "posted_on": "2026-01-01"},
        {"id": "experienced", "company": "B", "title": "Analyst", "city": "Pune", "experience": "3 years", "posted_on": "2026-12-02"},
        {"id": "new", "company": "C", "title": "Engineer", "city": "Bangalore", "experience": "Internship", "posted_on": "2026-12-01"},
    ]
    assert [job["id"] for job in search(jobs)] == ["new", "old"]
    assert [job["id"] for job in search(jobs, fresher_only=False)] == ["experienced", "new", "old"]


import pytest


@pytest.mark.parametrize(("city", "canonical"), [
    (" BANGALORE ", "Bengaluru"), ("bengaluru", "Bengaluru"),
    (" GURGAON ", "Gurugram"), ("gurugram", "Gurugram"),
    (" DELHI ", "New Delhi"), ("new delhi", "New Delhi"),
    (" NAVI MUMBAI ", "Mumbai"), ("mumbai", "Mumbai"), (" PUNE ", "Pune"),
])
def test_search_combines_canonical_city_and_title_substring(city, canonical):
    base = {"company": "Other", "experience": "Fresher", "posted_on": "2026-12-01"}
    jobs = [dict(base, title="Data ANALYST", city=canonical),
            dict(base, title="Engineer", city=canonical, company="Analyst Inc"),
            dict(base, title="Analyst", city="Elsewhere")]
    result = search(jobs, city=city, role_contains=" anALYst ")
    assert result == [jobs[0]]
    assert search(jobs, role_contains="analyst") == [jobs[0], jobs[2]]
    assert search(jobs, city=city) == jobs[:2]


@pytest.mark.parametrize("blank", [None, "", "   "])
def test_search_blank_filters_and_empty_results(blank):
    job = {"company": "A", "title": "Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-01-01"}
    assert search([job], city=blank, role_contains=blank) == [job]
    assert search([], city=blank, role_contains=blank) == []
    assert search([job], city="Mumbai") == []
    assert search([job], role_contains="Engineer") == []


def test_search_preserves_first_duplicate_fields_stable_order_and_input():
    from copy import deepcopy

    first = {"id": 1, "company": "Acme", "title": "Senior Analyst", "city": "Bangalore", "experience": "Fresher",
             "posted_on": "2026-01-01", "url": "https://x/original?utm_source=first", "extra": "retained"}
    duplicate = dict(first, id=2, company="ACME", title="SENIOR ANALYST", city="bengaluru",
                     posted_on="2026-12-01", experience="5 years", url="https://x/replaced")
    tied = dict(first, id=3, company="Other", city="BENGALURU")
    experienced = dict(first, id=4, company="Experienced", experience="3 years")
    eligible_copy = dict(experienced, id=5, experience="Fresher", posted_on="2026-12-02")
    unknown = dict(first, id=6, company="Unknown", experience="Not specified")
    jobs = [first, duplicate, tied, experienced, eligible_copy, unknown]
    before = deepcopy(jobs)
    expected = [dict(first, city="Bengaluru"), dict(tied, city="Bengaluru")]
    assert search(jobs) == expected
    assert search(jobs, fresher_only=False) == expected + [dict(experienced, city="Bengaluru"), dict(unknown, city="Bengaluru")]
    assert jobs == before
