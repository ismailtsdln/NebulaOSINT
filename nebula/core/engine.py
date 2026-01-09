import asyncio
from typing import List, Dict, Any, Optional
from nebula.network.requester import NetworkManager
from nebula.core.sites import SiteManager

class SearchEngine:
    """Orchestrates the asynchronous search process across platforms."""

    def __init__(self, site_manager: SiteManager, network_manager: NetworkManager):
        self.site_manager = site_manager
        self.network_manager = network_manager

    async def _scan_site(self, site: Dict[str, Any], username: str) -> Dict[str, Any]:
        """Scans a single site for a username."""
        url = site["url"].format(username)
        result = await self.network_manager.check_url(url)
        
        # Logic to determine if account exists based on error_type
        is_found = False
        if site["error_type"] == "status_code":
            if result["status_code"] == 200:
                is_found = True
            elif result["status_code"] == site.get("error_code", 404):
                is_found = False
        
        return {
            "site_name": site["name"],
            "username": username,
            "url": url,
            "status_code": result["status_code"],
            "found": is_found,
            "category": site.get("category", "unknown")
        }

    async def search(self, username: str, selected_sites: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """Starts an async search for a username."""
        sites = self.site_manager.get_sites()
        if selected_sites:
            sites = [s for s in sites if s["name"] in selected_sites]

        tasks = [self._scan_site(site, username) for site in sites]
        results = await asyncio.gather(*tasks)
        return list(results)
