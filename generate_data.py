"""
generate_data.py

Generates a synthetic dataset of community/field outreach visit records
for the outreach-doc-checker portfolio project.

IMPORTANT: This data is 100% simulated. Record IDs, staff IDs, and dates
are randomly generated for demonstration purposes only. There is no real
PII, no real organization, and no real program referenced anywhere in
this project.

Each record has the 12 documentation criteria defined in criteria.py,
represented as boolean columns. Per-field completion probabilities are
deliberately uneven (some fields are more commonly missed than others,
e.g. "supervisor_reviewed" and "follow_up_scheduled") to produce a
realistic-looking mix of complete and incomplete records.

Output: data/outreach_records.csv
"""

import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

from criteria import REQUIRED_CRITERIA

SEED = 42
NUM_RECORDS = 500

# Per-field probability that a given criterion is properly documented.
# Values are hand-picked (not derived from any real data) to create a
# realistic-looking spread of documentation gaps.
FIELD_COMPLETION_PROB = {
    "participant_id_recorded": 0.995,
    "consent_form_signed": 0.98,
    "contact_info_complete": 0.985,
    "visit_date_logged": 0.995,
    "outreach_type_recorded": 0.99,
    "location_recorded": 0.985,
    "staff_id_recorded": 0.99,
    "follow_up_scheduled": 0.965,
    "notes_complete": 0.975,
    "materials_distributed_logged": 0.98,
    "signature_present": 0.975,
    "supervisor_reviewed": 0.95,
}

OUTREACH_TYPES = ["home_visit", "phone_checkin", "community_event", "clinic_walkin"]
LOCATIONS = ["North District", "East District", "South District", "West District", "Central Hub"]

OUTPUT_PATH = Path(__file__).parent / "data" / "outreach_records.csv"


def random_date(rng, start: date, end: date) -> date:
    delta_days = (end - start).days
    return start + timedelta(days=rng.randint(0, delta_days))


def generate_records(num_records: int = NUM_RECORDS, seed: int = SEED) -> pd.DataFrame:
    rng = random.Random(seed)

    start_date = date(2026, 1, 1)
    end_date = date(2026, 7, 31)

    rows = []
    for i in range(1, num_records + 1):
        record = {
            "record_id": f"OUT-{i:05d}",
            "sim_staff_id": f"STAFF-{rng.randint(1, 40):03d}",
            "sim_visit_date": random_date(rng, start_date, end_date).isoformat(),
            "sim_outreach_type": rng.choice(OUTREACH_TYPES),
            "sim_location": rng.choice(LOCATIONS),
        }
        for field in REQUIRED_CRITERIA:
            prob = FIELD_COMPLETION_PROB[field]
            record[field] = rng.random() < prob
        rows.append(record)

    return pd.DataFrame(rows)


def main():
    df = generate_records()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Generated {len(df)} simulated outreach records -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
