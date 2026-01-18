#!/usr/bin/env python3
"""
Script to convert Excel data to JSON for the dashboard
Run this whenever you update the Excel file
"""

import openpyxl
import json
from datetime import datetime

def convert_excel_to_json(filename):
    wb = openpyxl.load_workbook(filename)
    all_data = {}

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        data = []
        headers = []

        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i == 0:
                headers = [str(cell) if cell is not None else f"Column{j}" for j, cell in enumerate(row)]
            else:
                # Skip completely empty rows
                if all(cell is None for cell in row):
                    continue

                row_dict = {}
                for j, cell in enumerate(row):
                    if cell is not None:
                        if isinstance(cell, datetime):
                            row_dict[headers[j]] = cell.strftime('%Y-%m-%d')
                        else:
                            row_dict[headers[j]] = cell
                    else:
                        row_dict[headers[j]] = None
                data.append(row_dict)

        all_data[sheet_name] = data

    return all_data

if __name__ == "__main__":
    print("Converting Excel to JSON...")
    data = convert_excel_to_json('Supply_Chain_Dashboard_Data.xlsx')

    with open('dashboard_data.json', 'w') as f:
        json.dump(data, f, indent=2)

    print("✓ Dashboard data updated successfully!")
    print(f"  Total records: {sum(len(v) for v in data.values())}")
    print("  Refresh your browser to see the changes")
