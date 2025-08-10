import matplotlib.pyplot as plt
import cartopy.crs as ccrs
from datetime import datetime, timedelta
from sgp4.api import Satrec
import numpy as np

def plot_orbit(tle_data):
    fig = plt.figure(figsize=(12, 6))
    ax = plt.axes(projection=ccrs.PlateCarree())
    ax.stock_img()
    ax.coastlines()

    for sat in tle_data:
        name = sat["name"]
        line1 = sat["line1"]
        line2 = sat["line2"]

        satrec = Satrec.twoline2rv(line1, line2)

        lats, lons = [], []
        now = datetime.utcnow()

        # Generate positions for the next 90 minutes
        for minute in range(0, 90, 2):
            t = now + timedelta(minutes=minute)
            e, r, v = satrec.sgp4(t.year, t.timetuple().tm_yday + (t.hour*3600 + t.minute*60 + t.second)/86400.0)
            if e == 0:  # 0 means success
                x, y, z = r
                lon = np.degrees(np.arctan2(y, x))
                lat = np.degrees(np.arctan2(z, np.sqrt(x**2 + y**2)))
                lats.append(lat)
                lons.append(lon)

        ax.plot(lons, lats, marker=".", label=name)

    ax.legend()
    plt.title("Satellite Orbits (Next 90 Minutes)")
    plt.show()

# Example usage:
tle_data = [
    {
        "name": "ISS (ZARYA)",
        "line1": "1 25544U 98067A   20344.54568287  .00001264  00000-0  29662-4 0  9993",
        "line2": "2 25544  51.6453  21.4611 0001111  51.5367  71.0411 15.48938430256943"
    },
    {
        "name": "FENGYUN 1C DEB",
        "line1": "1 30671U 99025E   20343.23799491  .00000734  00000-0  22183-3 0  9995",
        "line2": "2 30671  99.0742  25.8753 0024561 174.9045 185.2097 14.13419804762099"
    }
]

plot_orbit(tle_data)
