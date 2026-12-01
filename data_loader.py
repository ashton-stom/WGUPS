import csv
from hash_table import PackageHashTable


def load_packages(path):
    packages = PackageHashTable()
    notes_by_id = {}

    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            package_id = int(row["id"])
            note = row["notes"].strip()
            notes_by_id[package_id] = note
            status = "Delayed" if note.lower().startswith("delayed") else "At Hub"

            packages.insert(
                package_id,
                row["address"].strip(),
                row["deadline"].strip(),
                row["city"].strip(),
                row["zip"].strip(),
                int(row["weight"]),
                status=status,
            )

    return packages, notes_by_id


def load_distances(path):
    address_indices = {}
    rows = []

    with open(path, encoding="utf-8-sig", newline="") as file:
        for address, *values in csv.reader(file):
            street_address = address.splitlines()[0].strip()
            if street_address == "5383 S 900 East #104":
                street_address = "5383 South 900 East #104"

            row_index = len(rows)
            address_indices[street_address] = row_index

            rows.append([float(value) for value in values[:row_index + 1]])

    return address_indices, rows


def distance_between(start, end, address_indices, rows):
    start_index = address_indices[start]
    end_index = address_indices[end]

    return rows[max(start_index, end_index)][min(start_index, end_index)]