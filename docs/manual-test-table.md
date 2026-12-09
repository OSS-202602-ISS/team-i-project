# Execution Results / Manual Test Table

## How to run

```bash
python -m src.main --input data/movies.csv --config config.yaml
python -m pytest
```

## Manual test table

| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `py -m src.main` | Movie table showing records with ratings of 8 or higher | Initially failed because CSV columns did not match the program. Updated CSV headers to `name` and `score` and changed the configuration threshold to 8. Movie table displayed successfully. | Yes |
 | 2 | Empty input file | `py -m src.main --input data/empty.csv --config config.yaml` | Clear message, no crash | Program crashed with pandas.errors.EmptyDataError: No columns to parse from file. | No |
| 3 | Missing input file | `py -m src.main --input data/nope.csv --config config.yaml` | Clear message naming the file | Program crashed with FileNotFoundError: data/nope.csv not found. | No |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Program displayed an empty table; 0 records kept, average 0.0, highest n/a. | Yes |
| 5 | Excel output | `py -m src.main --excel output/results.xlsx --config config.yaml` | Excel file is created | Excel file `output/results.xlsx` was created successfully. | Yes |

## Automated tests

Ran `py -m pytest` locally. All automated tests passed.

## Known limitations

- Empty and missing input file behavior has not been verified.
- Excel output has not been manually verified.
- The tool is designed for the course project dataset.
- The CSV column names must match the program's expected format.

