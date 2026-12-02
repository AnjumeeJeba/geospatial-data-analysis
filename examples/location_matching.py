"""
Reference dataset matching using
synthetic geographic observations.
"""

from pathlib import Path

import pandas as pd

from coordinate_validation import validate_coordinates


def match_locations(observations, reference):
    """Match valid observations against reference cities."""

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

    known_locations = set(
        reference["location_key"].dropna()
    )

    result["match_status"] = "unmatched"

    matched = (
        result["valid_coordinates"]
        & result["location_key"].isin(known_locations)
    )

    result.loc[
        matched, "match_status"
    ] = "matched"

    result.loc[
        ~result["valid_coordinates"],
        "match_status"
    ] = "invalid"

    return result.drop(columns="location_key")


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

    results = match_locations(
        observations, reference
    )

    print("Location Matching Results")

    print(
        results[
            ["observation_id", "city", "match_status"]
        ].to_string(index=False)
    )

    print("\nMatching Summary:")
    print(results["match_status"].value_counts())


if __name__ == "__main__":
    main()
