#!/usr/bin/env python3
"""Script to generate sites.json database for NebulaOSINT."""

import json
import sys
from pathlib import Path


def generate_sites() -> list[dict]:
    """Generate the complete sites list."""
    # Import from the original data if you need to regenerate
    # For now, this is a placeholder
    print("This script is for regenerating sites.json if needed.")
    print("The current sites.json contains 223 platforms.")
    return []


def main() -> None:
    """Main function."""
    sites = generate_sites()
    
    if not sites:
        print("No sites to generate. Using existing database.")
        return
    
    output_path = Path(__file__).parent.parent / "data" / "sites.json"
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(sites, f, indent=2, ensure_ascii=False)
    
    print(f"Generated {len(sites)} sites to {output_path}")


if __name__ == "__main__":
    main()
