"""
Download awesome-design-md to Desktop
Run this script once — it downloads all 56 brand DESIGN.md files
from https://github.com/VoltAgent/awesome-design-md
and saves them to your Desktop in a format any AI platform can use.
"""

import os
import urllib.request
import json
from pathlib import Path

BASE_RAW = "https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main"
DESKTOP = Path.home() / "Desktop" / "awesome-design-md"

BRANDS = [
    "airbnb", "airtable", "apple", "bmw", "cal", "claude", "clay",
    "clickhouse", "cohere", "coinbase", "composio", "cursor", "elevenlabs",
    "expo", "ferrari", "figma", "framer", "hashicorp", "ibm", "intercom",
    "kraken", "lamborghini", "linear.app", "lovable", "minimax", "mintlify",
    "miro", "mistral.ai", "mongodb", "notion", "nvidia", "ollama",
    "opencode.ai", "pinterest", "posthog", "raycast", "renault", "replicate",
    "resend", "revolut", "runwayml", "sanity", "sentry", "spacex", "spotify",
    "stripe", "supabase", "superhuman", "tesla", "together.ai", "uber",
    "vercel", "voltagent", "warp", "webflow", "wise"
]

def fetch(url):
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            return r.read().decode("utf-8")
    except Exception as e:
        print(f"  ✗ Failed: {url} — {e}")
        return None

def main():
    print(f"Saving to: {DESKTOP}\n")
    DESKTOP.mkdir(parents=True, exist_ok=True)

    # Download main README
    print("Downloading README.md...")
    readme = fetch(f"{BASE_RAW}/README.md")
    if readme:
        (DESKTOP / "README.md").write_text(readme, encoding="utf-8")
        print("  ✓ README.md")

    # Download each brand's DESIGN.md
    all_designs = []
    success = 0

    for brand in BRANDS:
        print(f"Downloading {brand}...")
        url = f"{BASE_RAW}/design-md/{brand}/DESIGN.md"
        content = fetch(url)
        if content:
            # Save individual file
            brand_dir = DESKTOP / "design-md" / brand
            brand_dir.mkdir(parents=True, exist_ok=True)
            (brand_dir / "DESIGN.md").write_text(content, encoding="utf-8")
            print(f"  ✓ {brand}/DESIGN.md")

            # Collect for combined file
            all_designs.append(f"# Brand: {brand}\n\n{content}\n\n---\n\n")
            success += 1

    # Write combined ALL-DESIGNS.md (the key file for AI platforms)
    print("\nBuilding ALL-DESIGNS.md (single AI context file)...")
    combined_path = DESKTOP / "ALL-DESIGNS.md"
    header = (
        "# Awesome Design MD — All Brand Design Systems\n\n"
        "Source: https://github.com/VoltAgent/awesome-design-md\n\n"
        "This file contains all brand DESIGN.md files concatenated for easy AI context loading.\n\n"
        "---\n\n"
    )
    combined_path.write_text(header + "".join(all_designs), encoding="utf-8")
    print(f"  ✓ ALL-DESIGNS.md ({combined_path.stat().st_size // 1024} KB)")

    print(f"\n✅ Done! {success}/{len(BRANDS)} brands downloaded.")
    print(f"\nFolder: {DESKTOP}")
    print(f"\nFor AI platforms, use: {combined_path}")
    print("\nTip: Drop ALL-DESIGNS.md into any AI chat as context, or")
    print("reference individual design-md/{brand}/DESIGN.md files.")

if __name__ == "__main__":
    main()
