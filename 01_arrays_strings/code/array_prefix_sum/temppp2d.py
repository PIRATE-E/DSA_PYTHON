import random

from rich import box
from rich.console import Console
from rich.table import Table

console = Console()

row = 5
col = 5
og_matrix = [[random.randint(-100, 100) for _ in range(col)] for _ in range(row)]


p = [[0 for _ in range(0, col + 1)] for _ in range(0, row + 1)]

for r in range(1, row + 1):
    for c in range(1, col + 1):
        p[r][c] = p[r - 1][c] + p[r][c - 1] - p[r - 1][c - 1] + og_matrix[r - 1][c - 1]


def show_matrix(matrix: list[list[int]], name: str) -> None:
    # Adding show_lines=True and removing extra padding makes it a perfect grid
    grid = Table(show_header=False, box=box.SQUARE, show_lines=True)

    num_rows = len(matrix)
    num_cols = len(matrix[0])

    # Add a column for row indices, plus one for each matrix column
    grid.add_column(justify="center")
    for _ in range(num_cols):
        grid.add_column(justify="center")

    # Create and add the header row with column coordinates
    header_row = ["[red] [/red]"] + [f"[red]{c}[/red]" for c in range(num_cols)]
    grid.add_row(*header_row)

    # Add each matrix row with its prepended row coordinate
    for r_idx, row in enumerate(matrix):
        formatted_row = [f"[red]{r_idx}[/red]"] + [
            f"[green]{val}[/green]" for val in row
        ]
        grid.add_row(*formatted_row)

    console.print(name)
    console.print(grid)


if __name__ == "__main__":
    show_matrix(og_matrix, "original")
    show_matrix(p, "prefix_matrix 0 padding ")
