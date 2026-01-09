import asyncio
import httpx
from typing import Optional, Dict, Any, List

class NetworkManager:
    """Handles asynchronous HTTP requests for NebulaOSINT."""

    def __init__(
        self,
        timeout: int = 10,
        proxy: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        user_agent: str = "NebulaOSINT/0.1.0"
    ):
        self.timeout = timeout
        self.proxy = proxy
        self.headers = headers or {
            "User-Agent": user_agent,
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.5",
        }
        self.client: Optional[httpx.AsyncClient] = None

    async def __aenter__(self):
        proxies = {"all://": self.proxy} if self.proxy else None
        self.client = httpx.AsyncClient(
            proxies=proxies,
            headers=self.headers,
            timeout=self.timeout,
            follow_redirects=True
        )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.client:
            await self.client.aclose()

    async def request(
        self,
        url: str,
        method: str = "GET",
        **kwargs
    ) -> httpx.Response:
        """Sends an async HTTP request."""
        if not self.client:
            raise RuntimeError("NetworkManager must be used as an async context manager.")
        
        try:
            response = await self.client.request(method, url, **kwargs)
            return response
        except httpx.RequestError as exc:
            # Re-raise or handle as appropriate for Nebula OSINT engine
            raise exc

    async def check_url(self, url: str) -> Dict[str, Any]:
        """Checks if a URL exists/contains user profile."""
        try:
            response = await self.request(url)
            return {
                "status_code": response.status_code,
                "text": response.text,
                "url": str(response.url),
                "is_error": response.is_error,
                "success": response.status_code == 200
            }
        except Exception as e:
            return {
                "status_code": 0,
                "text": str(e),
                "url": url,
                "is_error": True,
                "success": False
            }
