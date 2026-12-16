"""Look up parcel records by street address in parcel-sample-wake.csv.

Run from Terminal:
    python3 level-3/lookup_parcel.py "9696 Buck Jones Road"
    python3 level-3/lookup_parcel.py "Buck Jones Rd" --city Garner
    python3 level-3/lookup_parcel.py "Buck Jones Rd" --zip 27610

Uses only the Python standard library. The CSV is opened read-only and every
field is read as text, so leading zeros in pin and zip are kept.
"""

import argparse
import csv
import json
import os
from typing import List, Optional, Union

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "parcel-sample-wake.csv")

NO_MATCH = "No parcel found for that address."
NOT_RECORDED = "not recorded"

# The only street types in the sample data.
STREET_TYPES = {
    "road": "rd",
    "street": "st",
    "avenue": "ave",
    "boulevard": "blvd",
}

RETURN_FIELDS = [
    "site_address",
    "city",
    "zip",
    "owner_name",
    "acreage",
    "last_sale_date",
    "last_sale_price",
]


def _normalize_address(text: str) -> List[str]:
    """Lowercase, collapse spaces, and shorten the street type. Returns the words."""
    words = text.lower().split()
    if words and words[-1] in STREET_TYPES:
        words[-1] = STREET_TYPES[words[-1]]
    return words


def _normalize_plain(text: str) -> str:
    """Lowercase and collapse spaces (used for city and zip)."""
    return " ".join(text.lower().split())


def _load_rows() -> List[dict]:
    with open(CSV_PATH, mode="r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _format_record(row: dict) -> dict:
    return {
        field: (row[field] if row[field].strip() else NOT_RECORDED)
        for field in RETURN_FIELDS
    }


def lookup_parcel(
    address: str, city: Optional[str] = None, zip: Optional[str] = None
) -> Union[List[dict], str]:
    """Return every matching parcel record, or "No parcel found for that address."

    - With a house number (e.g. "9696 Buck Jones Rd"), the whole address must match.
    - Without one (e.g. "Buck Jones Rd"), every parcel on that road matches.
    - city and zip are used only when more than one record matches. If exactly
      one record matches, it is returned whatever city or zip was given. If
      several match and none have the given city or zip, the result is
      "No parcel found for that address."
    """
    wanted = _normalize_address(address or "")
    if not wanted:
        return NO_MATCH
    has_number = wanted[0].isdigit()

    matches = []
    for row in _load_rows():
        record_words = _normalize_address(row["site_address"])
        if has_number:
            if record_words == wanted:
                matches.append(row)
        else:
            if record_words[1:] == wanted:
                matches.append(row)

    # city and zip are used only when more than one record matches.
    if len(matches) > 1:
        if city and city.strip():
            wanted_city = _normalize_plain(city)
            matches = [r for r in matches if _normalize_plain(r["city"]) == wanted_city]
        if zip and zip.strip():
            wanted_zip = zip.strip()
            matches = [r for r in matches if r["zip"].strip() == wanted_zip]

    if not matches:
        return NO_MATCH
    return [_format_record(r) for r in matches]


def main() -> None:
    parser = argparse.ArgumentParser(description="Look up a Wake County parcel by street address.")
    parser.add_argument("address", help='Street address, e.g. "9696 Buck Jones Rd"')
    parser.add_argument("--city", help="Optional city to narrow the results")
    parser.add_argument("--zip", help="Optional zip to narrow the results")
    args = parser.parse_args()

    result = lookup_parcel(args.address, city=args.city, zip=args.zip)
    if isinstance(result, str):
        print(result)
    else:
        print(f"{len(result)} record(s) found")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
