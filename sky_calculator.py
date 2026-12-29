from datetime import datetime
import astropy.units as u
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation, AltAz

# 1. Dictionary of major constellations and their approximate center coordinates (RA, Dec)
CONSTELLATIONS = {
    "Orion": SkyCoord(ra="05h35m", dec="-05d23m"),
    "Ursa Major (Big Dipper)": SkyCoord(ra="11h03m", dec="+56d22m"),
    "Cassiopeia": SkyCoord(ra="01h00m", dec="+60d00m"),
    "Leo": SkyCoord(ra="10h40m", dec="+13d00m"),
    "Scorpius": SkyCoord(ra="16h53m", dec="-30d44m"),
    "Taurus": SkyCoord(ra="04h35m", dec="+16d30m"),
}

def get_compass_direction(azimuth_deg: float) -> str:
    """Convert 0-360 degree azimuth into N, NE, E, SE, S, SW, W, NW."""
    directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    index = round(azimuth_deg / 45) % 8
    return directions[index]

def find_visible_constellations(lat: float, lon: float, obs_time_str: str):
    """Calculate which constellations are above the horizon for a given place & time."""
    observer_location = EarthLocation(lat=lat * u.deg, lon=lon * u.deg)
    observation_time = Time(obs_time_str)  # Format: "2026-12-15 21:00:00" (UTC)
    
    altaz_frame = AltAz(obstime=observation_time, location=observer_location)
    visible_list = []

    for name, coord in CONSTELLATIONS.items():
        local_sky = coord.transform_to(altaz_frame)
        altitude = local_sky.alt.deg
        azimuth = local_sky.az.deg

        # Altitude > 15 degrees means it is clearly visible above buildings/trees
        if altitude > 15.0:
            visible_list.append({
                "constellation": name,
                "altitude_deg": round(altitude, 1),
                "direction": get_compass_direction(azimuth),
                "azimuth_deg": round(azimuth, 1)
            })

    return visible_list

# Test block (runs only when you execute this file directly)
if __name__ == "__main__":
    # Kanpur coordinates: 26.4499° N, 80.3319° E (9:30 PM IST = 16:00 UTC)
    results = find_visible_constellations(26.4499, 80.3319, "2026-12-15 16:00:00")
    for item in results:
        print(f"{item['constellation']}: Look {item['direction']} ({item['altitude_deg']}° high)")