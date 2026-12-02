"""
Calculate approximate great-circle distances
between geographic coordinates.
"""

from math import radians, sin, cos, sqrt, asin, isfinite


def haversine_distance(lat1, lon1, lat2, lon2):
    """Return great-circle distance in kilometres."""

    for latitude, longitude in [
        (lat1, lon1), (lat2, lon2)
    ]:
        if not (
            isfinite(latitude)
            and isfinite(longitude)
            and -90 <= latitude <= 90
            and -180 <= longitude <= 180
        ):
            raise ValueError("Invalid coordinates.")

    earth_radius = 6371.0

    lat1, lon1, lat2, lon2 = map(
        radians,
        [lat1, lon1, lat2, lon2]
    )

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        sin(delta_lat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(delta_lon / 2) ** 2
    )

    distance = (
        2 * earth_radius
        * asin(sqrt(min(1.0, max(0.0, a))))
    )

    return distance


def main():
    helsinki = (60.1699, 24.9384)
    tampere = (61.4978, 23.7610)
    turku = (60.4518, 22.2666)
    oulu = (65.0121, 25.4651)

    destinations = {
        "Tampere": tampere,
        "Turku": turku,
        "Oulu": oulu
    }

    print("Distances from Helsinki:")

    for city, coordinates in destinations.items():
        distance = haversine_distance(
            *helsinki, *coordinates
        )

        print(f"{city}: {distance:.2f} km")


if __name__ == "__main__":
    main()
