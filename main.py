
import plotly.graph_objects as go
from skyfield.api import EarthSatellite, load
import numpy as np

# TLE data
satellites = [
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

ts = load.timescale()
t = ts.now()

# Get satellite positions
sat_lats = []
sat_lons = []
sat_names = []

for sat in satellites:
    satellite = EarthSatellite(sat["line1"], sat["line2"], sat["name"], ts)
    subpoint = satellite.at(t).subpoint()
    sat_lats.append(subpoint.latitude.degrees)
    sat_lons.append(subpoint.longitude.degrees)
    sat_names.append(sat["name"])

# Create Earth sphere
theta = np.linspace(0, 2*np.pi, 100)
phi = np.linspace(0, np.pi, 100)
theta, phi = np.meshgrid(theta, phi)

x = np.cos(theta) * np.sin(phi)
y = np.sin(theta) * np.sin(phi)
z = np.cos(phi)

# Create 3D plot
fig = go.Figure()

# Earth surface
fig.add_trace(go.Surface(x=x, y=y, z=z, colorscale="Earth", showscale=False, opacity=0.9))

# Satellites as scatter points
fig.add_trace(go.Scatter3d(
    x=np.cos(np.radians(sat_lons)) * np.cos(np.radians(sat_lats)),
    y=np.sin(np.radians(sat_lons)) * np.cos(np.radians(sat_lats)),
    z=np.sin(np.radians(sat_lats)),
    mode="markers+text",
    marker=dict(size=5, color="red"),
    text=sat_names,
    textposition="top center"
))

# Layout
fig.update_layout(
    scene=dict(
        xaxis=dict(showbackground=False),
        yaxis=dict(showbackground=False),
        zaxis=dict(showbackground=False),
    ),
    title="3D Satellite Tracker"
)

fig.show()








