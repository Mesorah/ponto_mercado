import math


def distance_in_meters(lat1, lon1, lat2, lon2):
    r = 6_371_000  # Raio médio da Terra em metros

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )

    return 2 * r * math.asin(math.sqrt(a))


CENTER = {
    'lat': -23.0336191,
    'lon': -50.0823099,
}
RADIUS = 150


def is_within_radius(lat, lon):
    return distance_in_meters(
        CENTER['lat'], CENTER['lon'], lat, lon
    ) <= RADIUS
