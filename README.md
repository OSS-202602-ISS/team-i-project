
# Tabulate vs PrettyTable: Movie Rating Comparison

A simple Python tool that reads movie information from a CSV file, selects movies rated 8 or higher, and displays the results using Tabulate and PrettyTable.

**Team I · Track A only**

## 1. What This Tool Does

This project compares two Python libraries, Tabulate and PrettyTable, by displaying the same movie information in two different table styles.

| Stage | Description |
|---|---|
| Input | `data/movies.csv` containing movie titles, release years, and ratings |
| Process | Uses Pandas to read the CSV file and keeps movies rated 8 or higher |
| Output | Displays the filtered movies using Tabulate and PrettyTable, followed by a summary |

## 2. Libraries Used

- **Pandas:** Reads movie information from the CSV file.
- **Tabulate:** Displays movie information in a formatted table.
- **PrettyTable:** Displays the same information in another table style.
- **PyYAML:** Reads project settings from `config.yaml`.

## 3. How to Run the Project

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the project:

```bash
python -m src.main
```

Run the automated tests:

```bash
python -m pytest
```

## 4. Example Input

The input file is `data/movies.csv`.

It contains three columns:

- `title`
- `year`
- `rating`

## 5. Processing Rule

The program keeps only movies with a rating of 8 or higher. Movies with ratings below 8 are excluded from the output.

## 6. Expected Output

The program displays:

- A movie table using Tabulate.
- The same movie table using PrettyTable.
- A summary showing the number of movies kept, average rating, and highest-rated movie.

For the current sample data, 5 movies are kept.

## 7. Testing

Run automated tests using:

```bash
python -m pytest
```

The previously recorded automated test result was **3 passed**.

## 8. Team Roles

- **Project Manager:** @pabitatamangbal002-eng
- **Developer:** @sabita2003
- **Documentation:** @brindatmg37-lang
- **Reviewer:** @brindatmg37-lang

## 9. Project Scope

This project follows Track A only. It demonstrates CSV input, a movie-rating filtering rule, and formatted terminal output using Tabulate and PrettyTable.

## 10. Known Limitations

- The tool currently supports CSV input files.
- Input files must follow the expected column format.
- Records without a valid score may cause processing errors.
- Excel output depends on the required Python packages being installed.
- The tool is designed for the course project dataset and may need changes for other data formats.
