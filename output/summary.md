# Outreach Documentation Completeness — Summary

*All figures below are generated from simulated data (`data/outreach_records.csv`,
fixed random seed 42). No real records, participants, or organizations are
represented.*

## Dataset

- Total simulated outreach records: **500**
- Required documentation criteria per record: **12**

## Required Criteria

1. `participant_id_recorded`
2. `consent_form_signed`
3. `contact_info_complete`
4. `visit_date_logged`
5. `outreach_type_recorded`
6. `location_recorded`
7. `staff_id_recorded`
8. `follow_up_scheduled`
9. `notes_complete`
10. `materials_distributed_logged`
11. `signature_present`
12. `supervisor_reviewed`

## Results

| Metric | Value |
|---|---|
| Records checked | 500 |
| Incomplete records flagged (before correction) | **100** |
| Completeness rate (before correction) | 80.0% |
| Records corrected in simulated follow-up pass | 90 |
| Records still incomplete after follow-up | 10 |
| **Completeness rate (after correction)** | **98.0%** |

**100 incomplete entries** were surfaced for correction out
of 500 simulated records (20.0% of
the dataset). After a simulated corrective follow-up pass (filling in missing
fields for 90 of the flagged records), simulated record
completeness rose from 80.0% to
**98.0%**.

## Remaining incomplete records (after simulated correction)

10 record(s) remained incomplete after the simulated
follow-up pass (e.g. participant unreachable, form lost) — see
`output/incomplete_records.csv` for the full pre-correction list with missing
criteria per record.
