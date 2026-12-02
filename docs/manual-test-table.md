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

Not tested yet

Not tested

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

3 passed

Yes

Automated test result
3 passed
Known limitations
The project currently uses the sample movie data in data/movies.csv.
The program filters movies using a rating threshold from config.yaml.
Missing input and Excel output still need additional testing.
