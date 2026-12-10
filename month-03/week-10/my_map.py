import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="karuasobagaji")
dumpsites = gpd.read_file("data/processed/karu_dumpsite.gpkg", layer="karu_dumpsite")

fig, ax = plt.subplots(figsize=(7, 8))
wards.plot(ax=ax, color="#E6F2F3", edgecolor="#0A4105")
dumpsites.plot(ax=ax, color="#1B0806", markersize=18)
ax.set_title("Dumpsites in Karu, Aso-Kodape, and Bagaji-Agada Wards")
ax.set_axis_off()
fig.savefig("month-03/week-10/My_map.png", dpi=150, bbox_inches="tight")
print("Map saved")