"""Ask a free Cloudflare Workers AI model to analyze data/countries.csv.

Setup:
    uv add openai python-dotenv
    Add CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN to .env

Run:
    uv run ai_analysis.py
"""

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
MODEL = "@cf/openai/gpt-oss-120b"  # capable free-plan reasoning model, good token budget


def build_summary(df: pd.DataFrame) -> str:
    """Compute a compact, token-friendly summary locally with pandas."""
    by_continent = (
        df.groupby("continent")
        .agg(
            countries=("name", "count"),
            population=("population", "sum"),
            area_km2=("area", "sum"),
        )
        .sort_values("population", ascending=False)
    )
    top_pop = df.nlargest(5, "population")
    top_area = df.nlargest(5, "area")
    smallest_pop = df.nsmallest(5, "population")
    density = df.assign(density=df["population"] / df["area"].replace(0, pd.NA))
    densest = density.nlargest(5, "density")

    cols = ["name", "continent", "population", "area"]
    sections = [
        f"Rows: {len(df)}, columns: {', '.join(df.columns)}",
        "Population and area by continent:\n" + by_continent.to_string(),
        "Top 5 countries by population:\n" + top_pop[cols].to_string(index=False),
        "Top 5 countries by area:\n" + top_area[cols].to_string(index=False),
        "5 smallest countries by population:\n" + smallest_pop[cols].to_string(index=False),
        "5 most densely populated countries (population / area):\n"
        + densest[cols + ["density"]].round(1).to_string(index=False),
    ]
    return "\n\n".join(sections)


def main() -> None:
    load_dotenv(BASE_DIR / ".env")

    account_id = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    api_token = os.environ.get("CLOUDFLARE_API_TOKEN")
    if not account_id or not api_token:
        raise SystemExit("Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in .env")

    df = pd.read_csv(BASE_DIR / "data" / "countries.csv")
    summary = build_summary(df)

    client = OpenAI(
        api_key=api_token,
        base_url=f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1",
    )

    prompt = (
        "Here is a compact summary of a countries dataset computed with pandas:\n\n"
        f"{summary}\n\n"
        "Based only on these numbers, give:\n"
        "1. Five key insights about the data.\n"
        "2. Three matplotlib charts worth creating, with the chart type and axes.\n"
        "Be concise and do not invent numbers."
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise data analyst."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1500,
    )

    message = response.choices[0].message
    print(message.content or "(model returned no text content)")
    if response.usage:
        neurons = getattr(response.usage, "neurons", None)
        budget = f" / ~{neurons:.0f} neurons of 10,000 daily" if neurons else ""
        print(
            f"\n[tokens: {response.usage.prompt_tokens} in / "
            f"{response.usage.completion_tokens} out{budget}]"
        )


if __name__ == "__main__":
    main()
