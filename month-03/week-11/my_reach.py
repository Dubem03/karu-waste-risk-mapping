import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="karuasobagaji").to_crs(epsg=32632)
dumpsites = gpd.read_file("data/processed/karu_dumpsite.gpkg", layer="karu_dumpsite").to_crs(epsg=32632)

distances = [250, 500, 1000, 2000]
colors = {
    250: "#990000",   # dark red (closest)
    500: "#E34A33",   # orange-red
    1000: "#FC8D59",  # orange
    2000: "#FDD49E",  # light peach/amber (farthest)
}

buffers = {}
for dist in distances:
    buf = dumpsites[["geometry"]].copy()
    buf["geometry"] = buf.buffer(dist)
    buffers[dist] = buf.dissolve()

# Optional: save the 1,000 m dissolved reach layer to data/processed/
buffers[1000].to_file(
    "data/processed/karu_buffer_1000m.gpkg",
    layer="buffer_1000m",
    driver="GPKG",
)

fig, ax = plt.subplots(figsize=(8, 8))
wards.plot(ax=ax, color="#E6F2F3", edgecolor="#037E8E", linewidth=1.2)

# Plot from largest to smallest so inner rings aren't covered up
for dist in sorted(distances, reverse=True):
    buffers[dist].plot(
        ax=ax,
        color=colors[dist],
        edgecolor=colors[dist],
        alpha=0.85,
    )

dumpsites.plot(ax=ax, color="#094923", markersize=18, zorder=5)

legend_handles = [
    Patch(facecolor=colors[d], edgecolor=colors[d], label=f"{d} m buffer")
    for d in distances
]
legend_handles.append(
    Patch(facecolor="#094923", edgecolor="#094923", label="Dumpsites")
)
ax.legend(handles=legend_handles, loc="lower left", frameon=True)

ax.set_title("Multi-Distance Dumpsite Buffers (250 m – 2,000 m)")
ax.set_axis_off()
fig.savefig("month-03/week-11/my_reach_map.png", dpi=150, bbox_inches="tight")
print("Saved multi-buffer map")