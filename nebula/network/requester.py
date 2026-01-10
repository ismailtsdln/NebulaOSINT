"""Network request handling module for NebulaOSINT."""

import asyncio
from typing import Any

import httpx


class NetworkManager:
    """Handles asynchronous HTTP requests for NebulaOSINT."""

    def __init__(
        self,
        timeout: int = 10,
        proxy: str | None = None,
        headers: dict[str, str] | None = None,
        user_agent: str = "NebulaOSINT/1.0.0",
    ) -> None:
        """Initialize the NetworkManager.

        Args:
            timeout: Request timeout in seconds.
            proxy: Optional proxy URL.
            headers: Optional custom headers.
            user_agent: User agent string.
        """
        self.timeout = timeout
        self.proxy = proxy
        self.headers = headers or {
            "User-Agent": user_agent,
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
        }
        self.client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> "NetworkManager":
        """Enter async context manager."""
        proxies = {"all://": self.proxy} if self.proxy else None
        self.client = httpx.AsyncClient(
            proxies=proxies,
            headers=self.headers,
            timeout=self.timeout,
            follow_redirects=True,
            http2=True,
        )
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: Any,
    ) -> None:
        """Exit async context manager."""
        if self.client:
            await self.client.aclose()

    async def request(
        self, url: str, method: str = "GET", **kwargs: Any
    ) -> httpx.Response:
        """Send an async HTTP request.

        Args:
            url: Target URL.
            method: HTTP method (GET, POST, etc.).
            **kwargs: Additional arguments for httpx request.

        Returns:
            HTTP response object.

        Raises:
            RuntimeError: If called outside context manager.
            httpx.RequestError: If request fails.
        """
        if not self.client:
            raise RuntimeError(
                "NetworkManager must be used as an async context manager."
            )

        try:
            response = await self.client.request(method, url, **kwargs)
            return response
        except httpx.RequestError as exc:
            # Re-raise the exception to be handled by caller
            raise exc

    async def check_url(self, url: str) -> dict[str, Any]:
        """Check if a URL exists/contains user profile.

        Args:
            url: URL to check.

        Returns:
            Dictionary containing response information.
        """
        try:
            response = await self.request(url)
            return {
                "status_code": response.status_code,
                "text": response.text,
                "url": str(response.url),
                "is_error": response.is_error,
                "success": response.status_code == 200,
            }
        except httpx.TimeoutException:
            return {
                "status_code": 0,
                "text": "Request timeout",
                "url": url,
                "is_error": True,
                "success": False,
            }
        except httpx.HTTPStatusError as e:
            return {
                "status_code": e.response.status_code,
                "text": str(e),
                "url": url,
                "is_error": True,
                "success": False,
            }
        except Exception as e:
            return {
                "status_code": 0,
                "text": str(e),
                "url": url,
                "is_error": True,
                "success": False,
            }

    async def check_multiple_urls(self, urls: list[str]) -> list[dict[str, Any]]:
        """Check multiple URLs concurrently.

        Args:
            urls: List of URLs to check.

        Returns:
            List of response dictionaries.
        """
        tasks = [self.check_url(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to error dictionaries
        processed_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                processed_results.append(
                    {
                        "status_code": 0,
                        "text": str(result),
                        "url": urls[i],
                        "is_error": True,
                        "success": False,
                    }
                )
            else:
                processed_results.append(result)

        return processed_results
