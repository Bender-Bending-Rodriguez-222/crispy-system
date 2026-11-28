# Follow-up finder. Reads a contact file and reports. It never sends anything.
import csv
from datetime import date

FILE = "sample_contacts.csv"
TODAY = date(2026, 11, 17)  # use date.today() for a real run

counts = {}
seen = set()
rows_seen = set()
duplicates = []
skipped = 0
due = []

with open(FILE, newline="") as f:
    for row in csv.DictReader(f):
        # Clean each value: no extra spaces, stage in the same case.
        name = row["first_name"].strip()
        company = row["company"].strip()
        stage = row["stage"].strip().title()
        # Skip rows with no stage, and count them.
        if stage == "":
            skipped += 1
            continue
        # Same first name at the same company is a possible duplicate. Flag it.
        key = (name.lower(), company.lower())
        if key in seen:
            duplicates.append(name + ", " + company)
        seen.add(key)
        # Count a row that repeats every value only once. Any other match
        # stays in the counts, because it may be a different person.
        row_key = key + (stage, row["last_activity"].strip())
        if row_key in rows_seen:
            continue
        rows_seen.add(row_key)
        counts[stage] = counts.get(stage, 0) + 1
        # Due: in Outreach or Connected, 7 or more days since the last touch.
        if stage in ("Outreach", "Connected"):
            days = (TODAY - date.fromisoformat(row["last_activity"].strip())).days
            if days >= 7:
                due.append((days, name, company, stage))

print("Contacts per stage:")
for stage, number in counts.items():
    print(" ", stage, number)
print("Skipped, no stage:", skipped)
print("Possible duplicates to check in GHL:", duplicates)
print("Due for a follow-up (7 or more days since the last touch):")
for days, name, company, stage in sorted(due, reverse=True):
    print(" ", name, "at", company, "|", stage, "|", days, "days")