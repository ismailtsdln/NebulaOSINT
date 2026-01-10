"""Site management module for NebulaOSINT."""

import json
import os
from typing import Any


class SiteManager:
    """Manages the site database for NebulaOSINT."""

    def __init__(self, sites_file: str = "data/sites.json") -> None:
        """Initialize the SiteManager.

        Args:
            sites_file: Path to the sites JSON file.
        """
        self.sites_file: str = sites_file
        self.sites: list[dict[str, Any]] = []
        self._load_sites()

    def _load_sites(self) -> None:
        """Load sites from the JSON file."""
        if not os.path.exists(self.sites_file):
            # Fallback to an empty list if file is missing
            self.sites = []
            return

        try:
            with open(self.sites_file, "r", encoding="utf-8") as f:
                self.sites = json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error parsing sites JSON: {e}")
            self.sites = []
        except Exception as e:
            print(f"Error loading sites: {e}")
            self.sites = []

    def get_sites(self, category: str | None = None) -> list[dict[str, Any]]:
        """Return the list of sites, optionally filtered by category.

        Args:
            category: Optional category to filter sites by.

        Returns:
            List of site dictionaries.
        """
        if category:
            return [s for s in self.sites if s.get("category") == category]
        return self.sites

    def add_site(self, site_data: dict[str, Any]) -> None:
        """Add a new site to the database (in-memory).

        Args:
            site_data: Dictionary containing site information.
        """
        self.sites.append(site_data)

    def save_sites(self) -> bool:
        """Save the current site list back to the JSON file.

        Returns:
            True if successful, False otherwise.
        """
        try:
            with open(self.sites_file, "w", encoding="utf-8") as f:
                json.dump(self.sites, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving sites: {e}")
            return False

    def get_site_count(self) -> int:
        """Get the total number of sites.

        Returns:
            Number of sites in the database.
        """
        return len(self.sites)

    def get_categories(self) -> list[str]:
        """Get a list of unique categories.

        Returns:
            List of unique category names.
        """
        categories = {site.get("category", "unknown") for site in self.sites}
        return sorted(categories)

    def get_category_stats(self) -> dict[str, int]:
        """Get statistics for each category.

        Returns:
            Dictionary mapping category names to site counts.
        """
        stats: dict[str, int] = {}
        for site in self.sites:
            category = site.get("category", "unknown")
            stats[category] = stats.get(category, 0) + 1
        return dict(sorted(stats.items()))
