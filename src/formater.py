from tabulate import tabulate
from wcwidth import wcswidth

def calculate_widths(rows, headers):
    widths = [max(wcswidth(str(cell)) for cell in col) for col in zip(*rows, headers)]
    return widths

def format_table(rows, headers):
    widths = calculate_widths(rows, headers)
    formatted_rows = []
    for row in rows:
        formatted_row = [f"{str(cell):<{width}}" for cell, width in zip(row, widths)]
        formatted_rows.append(formatted_row)
    formatted_headers = [f"{header:<{width}}" for header, width in zip(headers, widths)]
    return tabulate(formatted_rows, formatted_headers, tablefmt="grid")
