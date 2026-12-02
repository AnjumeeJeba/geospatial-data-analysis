"""
Automated tests for geographic data processing.
"""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[1]
        / "examples"
    )
)

from coordinate_validation import validate_coordinates
from location_matching import match_locations
from distance_calculation import haversine_distance


def test_valid_coordinates():
    data = pd.DataFrame({
        "latitude": [60.1699],
        "longitude": [24.9384]
    })

    result = validate_coordinates(data)

    assert bool(result["valid_coordinates"].iloc[0])


def test_invalid_coordinates():
    data = pd.DataFrame({
        "latitude": [100, 60],
        "longitude": [25, 200]
    })

    result = validate_coordinates(data)

    assert not result["valid_coordinates"].any()


def test_missing_coordinates():
    data = pd.DataFrame({
        "latitude": [None],
        "longitude": [24.9]
    })

    result = validate_coordinates(data)

    assert not bool(result["valid_coordinates"].iloc[0])


def test_location_matching():
    observations = pd.DataFrame({
        "city": ["Helsinki", "Espoo"],
        "latitude": [60.17, 60.21],
        "longitude": [24.94, 24.66]
    })

    reference = pd.DataFrame({
        "city": ["Helsinki"]
    })

    result = match_locations(
        observations, reference
    )

    assert result["match_status"].tolist() == [
        "matched", "unmatched"
    ]


def test_invalid_location_classification():
    observations = pd.DataFrame({
        "city": ["Helsinki"],
        "latitude": [120],
        "longitude": [24.94]
    })

    reference = pd.DataFrame({
        "city": ["Helsinki"]
    })

    result = match_locations(
        observations, reference
    )

    assert result["match_status"].iloc[0] == "invalid"


def test_identical_location_distance():
    distance = haversine_distance(
        60.1699, 24.9384,
        60.1699, 24.9384
    )

    assert distance == pytest.approx(0)


def test_distance_between_cities():
    distance = haversine_distance(
        60.1699, 24.9384,
        61.4978, 23.7610
    )

    assert 150 < distance < 170


def test_invalid_distance_coordinates():
    with pytest.raises(ValueError):
        haversine_distance(
            120, 25,
            60, 24
        )
