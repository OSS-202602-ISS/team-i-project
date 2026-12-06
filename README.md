Tabulate vs PrettyTable: Movie Rating Comparison
A simple Python tool that reads movie information from a CSV file, selects movies rated 8 or higher, and displays the results using Tabulate and PrettyTable.

Team I · Track: A only

1. What this tool does
This project compares two Python libraries, Tabulate and PrettyTable, by displaying the same movie information in two different table styles.

Stage

Description

Input

data/movies.csv containing movie titles, release years, and ratings

Process

Uses Pandas to read the CSV file and keeps movies with ratings of 8 or higher

Output

Displays the filtered movies using Tabulate and PrettyTable, followed by a summary

2. Libraries used
Pandas: Reads movie information from the CSV file.
Tabulate: Displays movie information in a formatted table.
PrettyTable: Displays the same information in another table style.
PyYAML: Reads project settings from config.yaml.
3. How to run the project
Open the project folder in VS Code and open a terminal.

Install the required libraries:

python -m pip install -r requirements.txt
Run the project:

python -m src.main
Run the tests:

python -m pytest
4. Example input
The input file is data/movies.csv.

It contains three columns:

title
year
rating
5. Processing rule
The program keeps only movies with a rating of 8 or higher.

Movies with ratings below 8 are not included in the output.

6. Expected output
The program displays:

A movie table using Tabulate.
The same movie table using PrettyTable.
A summary showing the number of movies kept, average rating, and highest-rated movie.
For the current sample data, 5 movies are kept.

7. Testing
The project tests are run using:

python -m pytest
The current test result is 3 passed.

8. Team roles
Project Manager: @pabitatamangbal002-eng
Developer: @sabita2003
Documentation:@brinda37-lang
Reviewer: @brinda37-lang
9. Project scope
This project follows Track A only. It demonstrates CSV input, one processing rule, and formatted terminal output using approved libraries.

```

The first run shows `2 failed, 1 passed`. Your goal: `3 passed`.

Nothing else in the template has to change for track A. When both functions are
done, `python -m src.main` prints a table and the summary line.

## 4. Difficulty tracks

- **Track A (required for every team)** - a small tool built with whitelist
  libraries. Fill the two blanks. Use your own input file and config. Rename
  things to match your topic. This is a complete project.
- **Track B (challenge, optional)** - Track A plus one extension of your own
  tool. For example: a second output format, one more whitelist library that the
  template does not use (`requests` for an API step), input validation with
  clear error messages, or a second processing rule with its own tests.

## 5. Repository map

```
config.yaml            settings your tool reads at start-up
data/                  sample input (replace with your own)
src/main.py            the one command that runs the tool
src/io_utils.py        input/output helpers - already written for you
src/process.py         >>> your two blanks <<<
tests/test_process.py  the bundled pytest example
docs/project-plan.md   required: topic, scope, roles, schedule
docs/manual-test-table.md  required: what you ran and what happened
THIRD_PARTY.md         required: the open source you used, and its licenses
AI_USAGE.md            required if you used AI (you almost certainly did)
CONTRIBUTING.md        how this team works: branches, commits, reviews
```

## 6. Team rules (from the syllabus)

- **No direct pushes to `main`.** `main` is protected. GitHub rejects a direct
  push to `main`. Work on a branch `feature/<name>-<task>`. Open a pull request.
  One teammate approves it. This teammate is not the author of the pull request.
  (GitHub does not let you approve your own pull request.) Then the author
  clicks **Merge pull request**. See `CONTRIBUTING.md`.
- **You must be able to explain every line you submit**, including lines an AI
  wrote. Log AI use in `AI_USAGE.md`.
- **No secrets, personal data, or internal school material** in this repository.

## 7. Stuck?

Ask for help in this order: ① ask AI → ② read the recipe card for the library
and the course FAQ → ③ ask your team → ④ ask the instructor. A recipe card shows
the install command, a short example and the one common error for each library.

## 8. Submission checklist

- [ ] Working source code, run with a single command
- [ ] `README.md` updated - what it does, how to run it, with an example
- [ ] `LICENSE` - team name and year filled in
- [ ] `requirements.txt` - pinned versions
- [ ] `THIRD_PARTY.md` - every library you used, with its license
- [ ] `AI_USAGE.md` - if you used AI
- [ ] `docs/project-plan.md`
- [ ] `docs/manual-test-table.md` - execution results
- [ ] 3+ issues, 3+ team pull requests, 1+ pull request per person
- [ ] 1+ round of peer review among teammates
- [ ] `python -m pytest` passes

- [ ] ---

## Known limitations

- The tool currently supports CSV input files.
- Input files must follow the expected column format.
- Records without a valid score may cause processing errors.
- Excel output depends on the required Python packages being installed.
- The tool is designed for the course project dataset and may need changes for other data formats.
