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

