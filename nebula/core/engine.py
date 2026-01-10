"""Search engine module for NebulaOSINT."""

import asyncio
from typing import Any

from nebula.core.sites import SiteManager
from nebula.network.requester import NetworkManager


class SearchEngine:
    """Orchestrates the asynchronous search process across platforms."""

    def __init__(
        self, site_manager: SiteManager, network_manager: NetworkManager
    ) -> None:
        """Initialize the SearchEngine.

        Args:
            site_manager: Manager for site database.
            network_manager: Manager for network requests.
        """
        self.site_manager = site_manager
        self.network_manager = network_manager

    async def _scan_site(self, site: dict[str, Any], username: str) -> dict[str, Any]:
        """Scan a single site for a username.

        Args:
            site: Site information dictionary.
            username: Username to search for.

        Returns:
            Dictionary containing scan results.
        """
        try:
            url = site["url"].format(username)
        except (KeyError, IndexError):
            return {
                "site_name": site.get("name", "Unknown"),
                "username": username,
                "url": "",
                "status_code": 0,
                "found": False,
                "category": site.get("category", "unknown"),
                "error": "Invalid URL template",
            }

        result = await self.network_manager.check_url(url)

        # Logic to determine if account exists based on error_type
        is_found = False
        if site.get("error_type") == "status_code":
            if result["status_code"] == 200:
                is_found = True
            elif result["status_code"] == site.get("error_code", 404):
                is_found = False
            else:
                # Uncertain status codes (e.g., 403, 503)
                is_found = False

        return {
            "site_name": site.get("name", "Unknown"),
            "username": username,
            "url": url,
            "status_code": result["status_code"],
            "found": is_found,
            "category": site.get("category", "unknown"),
        }

    async def search(
        self, username: str, selected_sites: list[str] | None = None
    ) -> list[dict[str, Any]]:
        """Start an async search for a username.

        Args:
            username: Username to search for.
            selected_sites: Optional list of site names to limit search to.

        Returns:
            List of result dictionaries.
        """
        sites = self.site_manager.get_sites()

        if selected_sites:
            sites = [s for s in sites if s.get("name") in selected_sites]

        if not sites:
            return []

        tasks = [self._scan_site(site, username) for site in sites]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Filter out exceptions and convert to list
        valid_results = []
        for result in results:
            if isinstance(result, Exception):
                # Log the exception but don't crash
                print(f"Error during search: {result}")
                continue
            valid_results.append(result)

        return valid_results

    async def search_multiple(
        self, usernames: list[str], selected_sites: list[str] | None = None
    ) -> dict[str, list[dict[str, Any]]]:
        """Search for multiple usernames.

        Args:
            usernames: List of usernames to search for.
            selected_sites: Optional list of site names to limit search to.

        Returns:
            Dictionary mapping usernames to their result lists.
        """
        results: dict[str, list[dict[str, Any]]] = {}

        for username in usernames:
            results[username] = await self.search(username, selected_sites)

        return results
