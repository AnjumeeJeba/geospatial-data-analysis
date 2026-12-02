"""
Interactive visualization of reference locations
using Folium and OpenStreetMap.
"""

from pathlib import Path

import folium
import pandas as pd

from coordinate_validation import validate_coordinates


def create_map(locations, output_path):
    """Generate an interactive geographic map."""

    locations = validate_coordinates(locations)

    valid = locations[
        locations["valid_coordinates"]
    ]

    city_map = folium.Map(
        location=[63.0, 25.0],
        zoom_start=5,
        tiles="OpenStreetMap"
    )

    for _, row in valid.iterrows():
        popup_text = (
            f"{row['city']}<br>"
            f"Region: {row['region']}<br>"
            f"Country: {row['country']}"
        )

        folium.CircleMarker(
            location=[
                row["latitude"],
                row["longitude"]
            ],
            radius=7,
            color="blue",
            fill=True,
            fill_opacity=0.7,
            tooltip=row["city"],
            popup=popup_text
        ).add_to(city_map)

    if not valid.empty:
        city_map.fit_bounds(
            valid[
                ["latitude", "longitude"]
            ].values.tolist()
        )

    city_map.save(str(output_path))

    return city_map


def main():
    root = Path(__file__).resolve().parents[1]

    locations = pd.read_csv(
        root / "data" / "reference_locations.csv"
    )

    output_path = root / "city_map.html"

    create_map(locations, output_path)

    print(f"Interactive map saved to: {output_path}")


if __name__ == "__main__":
    main()
