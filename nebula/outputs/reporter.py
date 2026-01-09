import json
import pandas as pd
from typing import List, Dict, Any
import os

class Reporter:
    """Handles exporting search results to various formats."""

    def __init__(self, results: List[Dict[str, Any]]):
        self.results = results
        self.df = pd.DataFrame(results)

    def to_json(self, filepath: str):
        """Exports results to a JSON file."""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2)
            return True
        except Exception as e:
            print(f"Error exporting to JSON: {e}")
            return False

    def to_csv(self, filepath: str):
        """Exports results to a CSV file."""
        try:
            self.df.to_csv(filepath, index=False)
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False

    def to_xlsx(self, filepath: str):
        """Exports results to an Excel file."""
        try:
            self.df.to_excel(filepath, index=False)
            return True
        except Exception as e:
            print(f"Error exporting to XLSX: {e}")
            return False

    def to_html(self, filepath: str):
        """Exports results to a simple HTML file."""
        try:
            html_content = self.df.to_html(classes='table table-striped', index=False)
            full_html = f"""
            <html>
            <head>
                <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css">
                <title>NebulaOSINT Report</title>
            </head>
            <body class="container mt-5">
                <h1>NebulaOSINT Search Results</h1>
                {html_content}
            </body>
            </html>
            """
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(full_html)
            return True
        except Exception as e:
            print(f"Error exporting to HTML: {e}")
            return False
