import asyncio
import click
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.panel import Panel
from rich import print as rprint

from nebula.core.sites import SiteManager
from nebula.network.requester import NetworkManager
from nebula.core.engine import SearchEngine
from nebula.core.permutation import PermutationEngine

console = Console()

BANNER = """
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

from nebula.outputs.reporter import Reporter

async def run_search(username: str, proxy: str = None, timeout: int = 10, fuzzy: bool = False):
    """Core async search orchestration for CLI."""
    site_manager = SiteManager()
    
    usernames = [username]
    if fuzzy:
        usernames = PermutationEngine.generate(username)
        rprint(f"[yellow]Info:[/yellow] Fuzzy search enabled. Checking {len(usernames)} variations.")

    all_results = []

    async with NetworkManager(proxy=proxy, timeout=timeout) as nm:
        engine = SearchEngine(site_manager, nm)
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=console
        ) as progress:
            
            for u in usernames:
                task = progress.add_task(f"[cyan]Searching for {u}...", total=len(site_manager.get_sites()))
                
                results = await engine.search(u)
                
                for res in results:
                    all_results.append(res)
                    progress.advance(task)

    return all_results

def display_results(results: list):
    """Displays search results in a Rich table."""
    table = Table(title="Search Results", show_header=True, header_style="bold magenta")
    table.add_column("Site", style="dim")
    table.add_column("Username")
    table.add_column("Status", justify="center")
    table.add_column("URL", style="blue")

    found_count = 0
    for res in results:
        if res["found"]:
            status = "[bold green]FOUND[/bold green]"
            table.add_row(res["site_name"], res["username"], status, res["url"])
            found_count += 1
    
    if found_count > 0:
        console.print(table)
        rprint(f"\n[bold green]Success:[/bold green] Found {found_count} matches.")
    else:
        rprint("\n[bold red]Note:[/bold red] No matches found.")

@click.command()
@click.argument("username")
@click.option("--proxy", help="Proxy URL (e.g. http://127.0.0.1:8080)")
@click.option("--timeout", default=10, help="Timeout per request in seconds")
@click.option("--fuzzy", is_flag=True, help="Enable fuzzy/permutation search")
@click.option("--csv", help="Save results to a CSV file")
@click.option("--json", "json_out", help="Save results to a JSON file")
@click.option("--html", help="Save results to an HTML file")
def main(username, proxy, timeout, fuzzy, csv, json_out, html):
    """NebulaOSINT CLI entry point."""
    rprint(Panel(BANNER, border_style="cyan"))
    
    try:
        results = asyncio.run(run_search(username, proxy, timeout, fuzzy))
        display_results(results)

        if results:
            reporter = Reporter(results)
            if csv:
                if reporter.to_csv(csv):
                    rprint(f"[green]Report saved to CSV: {csv}[/green]")
            if json_out:
                if reporter.to_json(json_out):
                    rprint(f"[green]Report saved to JSON: {json_out}[/green]")
            if html:
                if reporter.to_html(html):
                    rprint(f"[green]Report saved to HTML: {html}[/green]")

    except KeyboardInterrupt:
        rprint("\n[bold red]Aborted by user.[/bold red]")
    except Exception as e:
        rprint(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
