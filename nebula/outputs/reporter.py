"""Report generation module for NebulaOSINT."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    import pandas as pd

    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False


class Reporter:
    """Handles exporting search results to various formats."""

    def __init__(self, results: list[dict[str, Any]]) -> None:
        """Initialize the Reporter.

        Args:
            results: List of search result dictionaries.
        """
        self.results = results
        self.timestamp = datetime.now().isoformat()

        if PANDAS_AVAILABLE:
            try:
                self.df = pd.DataFrame(results)
            except Exception as e:
                print(f"Warning: Could not create DataFrame: {e}")
                self.df = None
        else:
            self.df = None

    def to_json(self, filepath: str) -> bool:
        """Export results to a JSON file.

        Args:
            filepath: Path to save the JSON file.

        Returns:
            True if successful, False otherwise.
        """
        try:
            output_path = Path(filepath)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            report = {
                "timestamp": self.timestamp,
                "total_results": len(self.results),
                "found_count": sum(1 for r in self.results if r.get("found")),
                "results": self.results,
            }

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(report, f, indent=2, ensure_ascii=False)

            return True
        except Exception as e:
            print(f"Error exporting to JSON: {e}")
            return False

    def to_csv(self, filepath: str) -> bool:
        """Export results to a CSV file.

        Args:
            filepath: Path to save the CSV file.

        Returns:
            True if successful, False otherwise.
        """
        if not PANDAS_AVAILABLE:
            print("Error: pandas is required for CSV export")
            return False

        if self.df is None:
            print("Error: DataFrame not available")
            return False

        try:
            output_path = Path(filepath)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            self.df.to_csv(output_path, index=False, encoding="utf-8")
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False

    def to_xlsx(self, filepath: str) -> bool:
        """Export results to an Excel file.

        Args:
            filepath: Path to save the Excel file.

        Returns:
            True if successful, False otherwise.
        """
        if not PANDAS_AVAILABLE:
            print("Error: pandas is required for Excel export")
            return False

        if self.df is None:
            print("Error: DataFrame not available")
            return False

        try:
            output_path = Path(filepath)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            self.df.to_excel(output_path, index=False, engine="openpyxl")
            return True
        except Exception as e:
            print(f"Error exporting to Excel: {e}")
            return False

    def to_html(self, filepath: str) -> bool:
        """Export results to an HTML file.

        Args:
            filepath: Path to save the HTML file.

        Returns:
            True if successful, False otherwise.
        """
        try:
            output_path = Path(filepath)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            # Count statistics
            total = len(self.results)
            found = sum(1 for r in self.results if r.get("found"))
            not_found = total - found

            # Group by category
            categories: dict[str, int] = {}
            for result in self.results:
                if result.get("found"):
                    category = result.get("category", "unknown")
                    categories[category] = categories.get(category, 0) + 1

            # Build HTML table rows
            rows = []
            for result in self.results:
                if result.get("found"):
                    rows.append(
                        f"""
                    <tr>
                        <td>{result.get("site_name", "N/A")}</td>
                        <td>{result.get("username", "N/A")}</td>
                        <td><span class="badge badge-success">FOUND</span></td>
                        <td>{result.get("category", "unknown")}</td>
                        <td><a href="{result.get("url", "#")}" target="_blank">{result.get("url", "N/A")}</a></td>
                    </tr>
                    """
                    )

            table_html = "\n".join(rows)

            # Category statistics
            category_stats = "\n".join(
                f"<li>{cat}: {count} site(s)</li>"
                for cat, count in sorted(categories.items())
            )

            html_template = """
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>NebulaOSINT Report</title>
                <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
                <style>
                    body {
                        padding: 20px;
                        background-color: #f8f9fa;
                    }
                    .header {
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        padding: 30px;
                        border-radius: 10px;
                        margin-bottom: 30px;
                    }
                    .stats-card {
                        margin-bottom: 20px;
                    }
                    .table {
                        background-color: white;
                    }
                    .footer {
                        margin-top: 30px;
                        text-align: center;
                        color: #6c757d;
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <h1>🌌 NebulaOSINT Report</h1>
                        <p class="mb-0">Generated: %(timestamp)s</p>
                    </div>

                    <div class="row stats-card">
                        <div class="col-md-4">
                            <div class="card text-white bg-primary">
                                <div class="card-body">
                                    <h5 class="card-title">Total Searches</h5>
                                    <h2>%(total)s</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="card text-white bg-success">
                                <div class="card-body">
                                    <h5 class="card-title">Found</h5>
                                    <h2>%(found)s</h2>
                                </div>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <div class="card text-white bg-secondary">
                                <div class="card-body">
                                    <h5 class="card-title">Not Found</h5>
                                    <h2>%(not_found)s</h2>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="card mb-4">
                        <div class="card-header">
                            <h5>Category Distribution</h5>
                        </div>
                        <div class="card-body">
                            <ul>
                                %(category_stats)s
                            </ul>
                        </div>
                    </div>

                    <div class="card">
                        <div class="card-header">
                            <h5>Detailed Results</h5>
                        </div>
                        <div class="card-body">
                            <div class="table-responsive">
                                <table class="table table-striped table-hover">
                                    <thead class="thead-dark">
                                        <tr>
                                            <th>Site</th>
                                            <th>Username</th>
                                            <th>Status</th>
                                            <th>Category</th>
                                            <th>URL</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        %(table_html)s
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>

                    <div class="footer">
                        <p>Generated by NebulaOSINT - Advanced User Reconnaissance Tool</p>
                    </div>
                </div>
            </body>
            </html>
            """

            html_content = html_template % {
                "timestamp": self.timestamp,
                "total": total,
                "found": found,
                "not_found": not_found,
                "category_stats": category_stats
                if category_stats
                else "<li>No results found</li>",
                "table_html": table_html
                if table_html
                else '<tr><td colspan="5" class="text-center">No results found</td></tr>',
            }

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(html_content)

            return True
        except Exception as e:
            print(f"Error exporting to HTML: {e}")
            return False

    def get_summary(self) -> dict[str, Any]:
        """Get a summary of the search results.

        Returns:
            Dictionary containing summary statistics.
        """
        total = len(self.results)
        found = sum(1 for r in self.results if r.get("found"))

        categories: dict[str, int] = {}
        for result in self.results:
            if result.get("found"):
                category = result.get("category", "unknown")
                categories[category] = categories.get(category, 0) + 1

        return {
            "total_searched": total,
            "found": found,
            "not_found": total - found,
            "success_rate": round((found / total * 100) if total > 0 else 0, 2),
            "categories": categories,
            "timestamp": self.timestamp,
        }

    def print_summary(self) -> None:
        """Print a summary of the search results to console."""
        summary = self.get_summary()

        print("\n" + "=" * 50)
        print("SEARCH SUMMARY")
        print("=" * 50)
        print(f"Total Searched: {summary['total_searched']}")
        print(f"Found: {summary['found']}")
        print(f"Not Found: {summary['not_found']}")
        print(f"Success Rate: {summary['success_rate']}%")
        print(f"\nCategories:")
        for cat, count in sorted(summary["categories"].items()):
            print(f"  - {cat}: {count}")
        print("=" * 50 + "\n")
