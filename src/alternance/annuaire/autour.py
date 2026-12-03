import math


def autour(point, km, directions=16):
    """Points (lat, lon) qui couvrent le disque de rayon km autour du point : le centre, puis deux cercles
    (moitié du rayon et rayon entier), pour retrouver tous les départements touchés."""
    res = [(point["lat"], point["lon"])]
    for distance in (km / 2, km):
        for i in range(directions):
            angle = 2 * math.pi * i / directions
            dlat = distance / 111.2 * math.cos(angle)
            dlon = distance / (111.2 * math.cos(math.radians(point["lat"]))) * math.sin(angle)
            res.append((round(point["lat"] + dlat, 4), round(point["lon"] + dlon, 4)))
    return res
