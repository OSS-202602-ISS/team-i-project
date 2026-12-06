"""Input and output helpers for the Team I project."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml
from loguru import logger
from rich.console import Console
from tabulate import tabulate
from prettytable import PrettyTable

console = Console()


def load_config(path: str | Path) -> dict:
    """Read config.yaml into a plain dictionary."""
    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    logger.info("Loaded config from {}", path)
    return config


def read_records(path: str | Path) -> list[dict]:
    """Read the input CSV into a list of dictionaries."""
    try:
        frame = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        logger.warning("The input file is empty: {}", path)
        return []
    except FileNotFoundError:
        logger.error("Input file not found: {}", path)
        return []

    records = frame.to_dict(orient="records")
    logger.info("Read {} records from {}", len(records), path)
    return records


def render_table(records: list[dict], title: str) -> None:
    """Print movie data using Tabulate and PrettyTable."""
    headers = ["Title", "Year", "Rating"]
    rows = [
        [record["title"], record["year"], record["rating"]]
        for record in records
    ]

    print("\n" + title + " - Tabulate")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

    print("\n" + title + " - PrettyTable")
    table = PrettyTable()
    table.field_names = headers

    for row in rows:
        table.add_row(row)

    print(table)


def save_excel(records: list[dict], path: str | Path) -> None:
    """Save the records as an Excel file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_excel(path, index=False)
    logger.info("Saved {} records to {}", len(records), path)
    console.print(f"Saved [bold]{path}[/bold]")
