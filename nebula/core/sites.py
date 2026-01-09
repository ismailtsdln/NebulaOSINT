import json
import os
from typing import List, Dict, Any

class SiteManager:
    """Manages the site database for NebulaOSINT."""

    def __init__(self, sites_file: str = "data/sites.json"):
        self.sites_file = sites_file
        self.sites: List[Dict[str, Any]] = []
        self._load_sites()

    def _load_sites(self):
        """Loads sites from the JSON file."""
        if not os.path.exists(self.sites_file):
            # Fallback to an empty list or a default set if file is missing
            self.sites = []
            return

        try:
            with open(self.sites_file, 'r', encoding='utf-8') as f:
                self.sites = json.load(f)
        except Exception as e:
            print(f"Error loading sites: {e}")
            self.sites = []

    def get_sites(self, category: str = None) -> List[Dict[str, Any]]:
        """Returns the list of sites, optionally filtered by category."""
        if category:
            return [s for s in self.sites if s.get("category") == category]
        return self.sites

    def add_site(self, site_data: Dict[str, Any]):
        """Adds a new site to the database (in-memory)."""
        self.sites.append(site_data)

    def save_sites(self):
        """Saves the current site list back to the JSON file."""
        try:
            with open(self.sites_file, 'w', encoding='utf-8') as f:
                json.dump(self.sites, f, indent=2)
        except Exception as e:
            print(f"Error saving sites: {e}")
