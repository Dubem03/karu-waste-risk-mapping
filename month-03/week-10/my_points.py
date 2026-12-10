import pandas as pd
import geopandas as gpd
table = pd.read_csv("data/raw/karu_dumpsite.csv")
print(table.head(3))

dumpsites = gpd.GeoDataFrame(
    table,
    geometry=gpd.points_from_xy(table["Longitude"], table["Latitude"]),
    crs="EPSG:4326",
)
print(dumpsites.head(3))
print(dumpsites.crs)

dumpsites.to_file("data/processed/karu_dumpsite.gpkg", layer="karu_dumpsite", driver="GPKG")
print("Saved", len(dumpsites), "dumpsites")