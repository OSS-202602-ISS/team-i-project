Execution Results / Manual Test Table
How to run
python -m src.main
python -m pytest
Manual test table
#

Case

Command / input

Expected

What actually happened

Pass?

1

Normal input

python -m src.main

Display movies rated 8 or higher in two table formats

Read 7 movies and displayed 5 qualifying movies using Tabulate and PrettyTable. Summary showed 5 records kept, average 9.0, and highest-rated movie The Shawshank Redemption.

Yes

2
Empty input file
python -m src.main --input data/empty.csv
Clear message, no crash
Program handled the empty CSV file without crashing. Both tables were empty. 
Summary showed 0 records, average 0.0, highest n/a.
Yes

3

Missing input file

Not tested yet

Clear message naming the file
## How to run

```bash
python -m src.main --input data/movies.csv --config config.yaml
python -m pytest
```

Not tested yet

Not tested
| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `py -m src.main` | Movie table showing records with ratings of 8 or higher | Initially failed because CSV columns did not match the program. Updated CSV headers to `name` and `score` and changed the configuration threshold to 8. Movie table displayed successfully. | Yes |
 | 2 | Empty input file | `py -m src.main --input data/empty.csv --config config.yaml` | Clear message, no crash | Program crashed with pandas.errors.EmptyDataError: No columns to parse from file. | No |
| 3 | Missing input file | `py -m src.main --input data/nope.csv --config config.yaml` | Clear message naming the file | Program crashed with FileNotFoundError: data/nope.csv not found. | No |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Program displayed an empty table; 0 records kept, average 0.0, highest n/a. | Yes |
| 5 | Excel output | `py -m src.main --excel output/results.xlsx --config config.yaml` | Excel file is created | Excel file `output/results.xlsx` was created successfully. | Yes |

4

Threshold keeps nothing

Not tested yet

Empty result, count 0, no crash

Not tested yet

Not tested

5

Excel output

Not tested yet

Excel file is created successfully

Not tested yet

Not tested

6

Automated tests

python -m pytest

All tests pass
Ran `py -m pytest` locally. All automated tests passed.

3 passed

Yes

Automated test result
3 passed
Known limitations
The project currently uses the sample movie data in data/movies.csv.
The program filters movies using a rating threshold from config.yaml.
Missing input and Excel output still need additional testing.
- Empty and missing input file behavior has not been verified.
- Excel output has not been manually verified.
- The tool is designed for the course project dataset.
- The CSV column names must match the program's expected format.

