"""
Geographic enrichment through public
reference location information.
"""

from pathlib import Path

import pandas as pd

from coordinate_validation import validate_coordinates


def enrich_locations(observations, reference):
    """Enrich valid observations with geographic metadata."""

    result = validate_coordinates(observations)
    reference = reference.copy()

    result["location_key"] = (
        result["city"]
        .astype("string")
        .str.strip()
        .str.casefold()
    )

    reference["location_key"] = (
        reference["city"]
        .astype("string")
        .str.strip()
        .str.casefold()
    )

    metadata = reference[
        ["location_key", "region", "country"]
    ].dropna(subset=["location_key"])

    enriched = result.merge(
        metadata,
        on="location_key",
        how="left",
        validate="many_to_one"
    )

    enriched.loc[
        ~enriched["valid_coordinates"],
        ["region", "country"]
    ] = pd.NA

    enriched["region"] = (
        enriched["region"].fillna("Unknown")
    )

    enriched["country"] = (
        enriched["country"].fillna("Unknown")
    )

    return enriched.drop(columns="location_key")


def main():
    data_directory = (
        Path(__file__).resolve().parents[1]
        / "data"
    )

    observations = pd.read_csv(
        data_directory / "sample_observations.csv"
    )

    reference = pd.read_csv(
        data_directory / "reference_locations.csv"
    )

    enriched = enrich_locations(
        observations, reference
    )

    print("Geographically Enriched Observations:")

    print(
        enriched[
            ["city", "region", "country"]
        ].to_string(index=False)
    )

    print("\nRegional Distribution:")
    print(enriched["region"].value_counts())


if __name__ == "__main__":
    main()
