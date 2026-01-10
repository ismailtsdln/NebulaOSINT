"""Command-line interface for NebulaOSINT."""

import asyncio
import sys
from typing import Any

import click
from rich import print as rprint
from rich.console import Console
from rich.panel import Panel
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
)
from rich.table import Table

from nebula.core.engine import SearchEngine
from nebula.core.permutation import PermutationEngine
from nebula.core.sites import SiteManager
from nebula.network.requester import NetworkManager
from nebula.outputs.reporter import Reporter

console = Console()

BANNER = r"""
[bold cyan]
      _   __     __            __      ____  _____ _____ _   _ _____
     | \ | |    | |           | |    / __ \|  ___|_   _| \ | |_   _|
     |  \| | ___| |__  _   _  | |   | |  | | |___  | | |  \| | | |
     | . ` |/ _ \ '_ \| | | | | |   | |  | |\___ \ | | | . ` | | |
     | |\  |  __/ |_) | |_| | | |___| |__| |____| || |_| |\  |_| |_
     |_| \_|\___|_.__/ \__,_| |______\____/|_____/_____|_| \_|_____|
[/bold cyan]
[bold white]   NebulaOSINT - Advanced User Reconnaissance Tool [/bold white]
"""


async def run_search(
    username: str,
    proxy: str | None = None,
    timeout: int = 10,
    fuzzy: bool = False,
) -> list[dict[str, Any]]:
    """Core async search orchestration for CLI.

    Args:
        username: Username to search for.
        proxy: Optional proxy URL.
        timeout: Request timeout in seconds.
        fuzzy: Enable fuzzy/permutation search.

    Returns:
        List of search results.
    """
    site_manager = SiteManager()

    usernames = [username]
    if fuzzy:
        usernames = PermutationEngine.generate(username)
        rprint(
            f"[yellow]Info:[/yellow] Fuzzy search enabled. "
            f"Checking {len(usernames)} variations."
        )

    all_results = []

    async with NetworkManager(proxy=proxy, timeout=timeout) as nm:
        engine = SearchEngine(site_manager, nm)

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=console,
        ) as progress:
            for u in usernames:
                sites = site_manager.get_sites()
                task = progress.add_task(
                    f"[cyan]Searching for {u}...", total=len(sites)
                )

                results = await engine.search(u)

                for res in results:
                    all_results.append(res)
                    progress.advance(task)

    return all_results


def display_results(results: list[dict[str, Any]]) -> None:
    """Display search results in a Rich table.

    Args:
        results: List of search result dictionaries.
    """
    table = Table(title="Search Results", show_header=True, header_style="bold magenta")
    table.add_column("Site", style="dim")
    table.add_column("Username")
    table.add_column("Status", justify="center")
    table.add_column("URL", style="blue")

    found_count = 0
    for res in results:
        if res.get("found"):
            status = "[bold green]FOUND[/bold green]"
            table.add_row(
                res.get("site_name", "N/A"),
                res.get("username", "N/A"),
                status,
                res.get("url", "N/A"),
            )
            found_count += 1

    if found_count > 0:
        console.print(table)
        rprint(f"\n[bold green]Success:[/bold green] Found {found_count} matches.")
    else:
        rprint("\n[bold yellow]Note:[/bold yellow] No matches found.")


@click.command()
@click.argument("username")
@click.option("--proxy", help="Proxy URL (e.g. http://127.0.0.1:8080)")
@click.option("--timeout", default=10, help="Timeout per request in seconds", type=int)
@click.option("--fuzzy", is_flag=True, help="Enable fuzzy/permutation search")
@click.option("--csv", help="Save results to a CSV file")
@click.option("--json", "json_out", help="Save results to a JSON file")
@click.option("--html", help="Save results to an HTML file")
def main(
    username: str,
    proxy: str | None,
    timeout: int,
    fuzzy: bool,
    csv: str | None,
    json_out: str | None,
    html: str | None,
) -> None:
    """NebulaOSINT CLI - Advanced Username Reconnaissance Tool.

    Search for USERNAME across 223+ platforms.

    Examples:
        \b
        nebula johndoe
        nebula johndoe --fuzzy
        nebula johndoe --csv results.csv --html report.html
        nebula johndoe --timeout 20 --proxy http://127.0.0.1:8080
    """
    rprint(Panel(BANNER, border_style="cyan"))

    try:
        # Validate username
        if not username or len(username.strip()) == 0:
            rprint("[bold red]Error:[/bold red] Username cannot be empty.")
            sys.exit(1)

        if not PermutationEngine.is_valid_username(username):
            rprint(
                "[bold yellow]Warning:[/bold yellow] Username may contain "
                "invalid characters."
            )

        # Run search
        results = asyncio.run(run_search(username, proxy, timeout, fuzzy))

        # Display results
        display_results(results)

        # Export results
        if results:
            reporter = Reporter(results)

            # Print summary
            reporter.print_summary()

            # Export to requested formats
            if csv:
                if reporter.to_csv(csv):
                    rprint(f"[green]✓[/green] Report saved to CSV: {csv}")
                else:
                    rprint(f"[red]✗[/red] Failed to save CSV: {csv}")

            if json_out:
                if reporter.to_json(json_out):
                    rprint(f"[green]✓[/green] Report saved to JSON: {json_out}")
                else:
                    rprint(f"[red]✗[/red] Failed to save JSON: {json_out}")

            if html:
                if reporter.to_html(html):
                    rprint(f"[green]✓[/green] Report saved to HTML: {html}")
                else:
                    rprint(f"[red]✗[/red] Failed to save HTML: {html}")
        else:
            rprint("[yellow]No results to export.[/yellow]")

    except KeyboardInterrupt:
        rprint("\n[bold red]Aborted by user.[/bold red]")
        sys.exit(130)
    except Exception as e:
        rprint(f"\n[bold red]Error:[/bold red] {e}")
        console.print_exception(show_locals=False)
        sys.exit(1)


if __name__ == "__main__":
    main()
