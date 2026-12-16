# Scope: lookup_parcel connection

## What it does

Creates a function called lookup_parcel, connected to Claude as a tool, that looks up a parcel record by address in level-3/parcel-sample-wake.csv (the 250-record Wake County sample). Claude calls it when someone asks about an address, so the answer comes from the record instead of a guess.

Input:
- A street address (required), for example: 9696 Buck Jones Rd
- City and zip (optional). Used only to narrow it down when more than one record matches.

Matching:
- Ignores capital letters.
- Treats extra spaces as one space.
- Treats these as the same: Rd/Road, St/Street, Ave/Avenue, Blvd/Boulevard. These are the only street types in the sample data.
- If no house number is given (for example: Buck Jones Rd), returns every parcel on that road.

Returns, for each matching record:
- site_address (as written in the record)
- city
- zip
- owner_name
- acreage
- last_sale_date
- last_sale_price
- city and owner_name are returned exactly as written in the record; they are not reformatted.

Blank fields:
- Any blank field is returned as: not recorded (never 0).

No match:
- Returns exactly: No parcel found for that address.

More than one match:
- Returns every matching record, with city and zip, so the person can choose. It does not pick one.
- If a city or zip is given and none of the matching records have it, returns exactly: No parcel found for that address.

## What it does not do

- Searches by street address only, not by owner name or pin.
- Does not correct typos or misspellings (for example, it will not match "Bck Jones Rd" to "Buck Jones Rd").
- Does not handle other street types or abbreviations, such as Ln/Lane, Ct/Court, Dr/Drive, Pkwy/Parkway, Cir/Circle, or directions like N/North. The sample data has no addresses that use them.
- Does not look up parcels outside the 250-record sample. If an address is not in the file, it returns "No parcel found for that address." and Claude does not fill in an answer from its own knowledge.
- Does not return pin, zoning, land_use, heated_sqft, year_built, assessed_value, or tax_district.
- Does not answer the other README questions (parcels over an acre, counts by land use and zip). Those are for later modules.
- Does not change parcel-sample-wake.csv. The data file is read-only.
- Runs only on my Mac. It is not deployed or reachable by anyone else (that comes in later modules).
- The agent does not commit or push; I do that myself.
- No API keys, passwords, or connection strings are committed.

## How I will know it works

For tests 1 to 7, I call lookup_parcel directly (the way the agent shows me) with the input listed. Expected values come from the CSV rows, which I looked up before the build.

1. Capitals, double space, Road/RD, and blank sale fields.
   Input: 9696 Buck Jones Road
   Pass if: exactly 1 record comes back with site_address "9696  BUCK JONES RD", city Cary, zip 27610, owner_name "KING, ROBERT & STEVEN", acreage 0.418, last_sale_date "not recorded", last_sale_price "not recorded" (not 0).

2. Boulevard/BLVD and double space.
   Input: 5241 Western Boulevard
   Pass if: exactly 1 record comes back with site_address "5241  WESTERN BLVD", city APEX, zip 27609, owner_name "FALLS POINT ASSOCIATES LP", acreage 9.816, last_sale_date 2015-01-22, last_sale_price 2199858.

3. Avenue/AVE, double space, and blank owner.
   Input: 9501 New Bern Avenue
   Pass if: exactly 1 record comes back with site_address "9501  NEW BERN AVE", city Cary, zip 27607, owner_name "not recorded", acreage 0.158, last_sale_date 2022-02-02, last_sale_price 555970.

4. Street/ST, and city returned as written.
   Input: 2880 Hillsborough Street
   Pass if: exactly 1 record comes back with site_address "2880 Hillsborough St", city raleigh (lowercase, as written), zip 27604, owner_name "WAKEFIELD ASSOCIATES LP", acreage 2.588, last_sale_date 2021-04-20, last_sale_price 3221830.

5. No house number returns every parcel on the road.
   Input: Buck Jones Rd
   Pass if: exactly 15 records come back, matching the 15 rows from: grep -i "buck jones" level-3/parcel-sample-wake.csv

6. City narrows the results.
   Input: Buck Jones Rd, city Garner
   Pass if: exactly 3 records come back: 1751, 7974, and 6049 Buck Jones Rd.

7. No match.
   First confirm it is not in the data: grep -i "123 main" level-3/parcel-sample-wake.csv prints nothing.
   Input: 123 Main St
   Pass if: it returns exactly:   No parcel found for that address.

8. Claude uses the function (screenshot for the PDF).
   Ask Claude: Who owns 9696 Buck Jones Road, and how big is it?
   Pass if: the lookup_parcel call is visible, and Claude's answer gives owner KING, ROBERT & STEVEN and 0.418 acres.

9. Claude does not guess when there is no record.
   Ask Claude: Who owns 123 Main St?
   Pass if: the lookup_parcel call is visible, Claude says no parcel was found, and it does not give an owner name or acreage.

10. The data file is unchanged.
   Run after the build: git diff --stat level-3/parcel-sample-wake.csv
   Pass if: it prints nothing.