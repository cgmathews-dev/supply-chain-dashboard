#!/usr/bin/env python3
"""
File watcher that automatically updates dashboard when Excel file is modified
"""

import time
import sys
import openpyxl
import json
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class ExcelFileHandler(FileSystemEventHandler):
    def __init__(self, excel_file, json_file):
        self.excel_file = excel_file
        self.json_file = json_file
        self.last_modified = time.time()

    def on_modified(self, event):
        # Check if it's our Excel file
        if event.src_path.endswith(self.excel_file):
            # Debounce - Excel often triggers multiple events when saving
            current_time = time.time()
            if current_time - self.last_modified < 2:
                return

            self.last_modified = current_time
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Detected change in {self.excel_file}", flush=True)
            self.convert_excel_to_json()

    def convert_excel_to_json(self):
        try:
            # Add a small delay to ensure file is fully written
            time.sleep(0.5)

            wb = openpyxl.load_workbook(self.excel_file)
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

            with open(self.json_file, 'w') as f:
                json.dump(all_data, f, indent=2)

            total_records = sum(len(v) for v in all_data.values())
            print(f"✓ Dashboard updated! ({total_records} records)", flush=True)
            print("  Your browser will auto-refresh within 30 seconds", flush=True)

        except Exception as e:
            print(f"✗ Error updating dashboard: {e}", flush=True)

if __name__ == "__main__":
    excel_file = "Supply_Chain_Dashboard_Data.xlsx"
    json_file = "dashboard_data.json"

    print("=" * 60, flush=True)
    print("📊 Supply Chain Dashboard - Auto-Update Watcher", flush=True)
    print("=" * 60, flush=True)
    print(f"Monitoring: {excel_file}", flush=True)
    print(f"Output: {json_file}", flush=True)
    print("\nWatching for changes... (Press Ctrl+C to stop)", flush=True)
    print("-" * 60, flush=True)

    event_handler = ExcelFileHandler(excel_file, json_file)
    observer = Observer()
    observer.schedule(event_handler, path='.', recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nStopping watcher...")
        observer.stop()

    observer.join()
    print("Watcher stopped.")
