"""
Geographic coordinate validation using
synthetic location observations.
"""

from pathlib import Path

import pandas as pd


def validate_coordinates(data):
    """Identify missing and out-of-range coordinates."""

    result = data.copy()

    result["latitude"] = pd.to_numeric(
        result["latitude"], errors="coerce"
    )

    result["longitude"] = pd.to_numeric(
        result["longitude"], errors="coerce"
    )

    result["valid_coordinates"] = (
        result["latitude"].between(-90, 90)
        & result["longitude"].between(-180, 180)
    )

    return result


def main():
    dataset_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "sample_observations.csv"
    )

    data = pd.read_csv(dataset_path)
    validated = validate_coordinates(data)

    valid = validated[
        validated["valid_coordinates"]
    ]

    invalid = validated[
        ~validated["valid_coordinates"]
    ]

    print("Coordinate Validation Summary")
    print(f"Total observations: {len(validated)}")
    print(f"Valid observations: {len(valid)}")
    print(f"Invalid observations: {len(invalid)}")

    print("\nInvalid records:")
    print(invalid.to_string(index=False))


if __name__ == "__main__":
    main()
