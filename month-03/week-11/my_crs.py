import geopandas as gpd

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="karuasobagaji")
dumpsites = gpd.read_file("data/processed/karu_dumpsite.gpkg", layer="karu_dumpsite")
roads = gpd.read_file("data/processed/my_roads.gpkg")

print("Wards CRS:", wards.crs, "| Estimated UTM:", wards.estimate_utm_crs())
print("Dumpsites CRS:", dumpsites.crs, "| Estimated UTM:", dumpsites.estimate_utm_crs())
print("Roads CRS:", roads.crs, "| Estimated UTM:", roads.estimate_utm_crs())

wards_utm = wards.to_crs(epsg=32632)
dumpsites_utm = dumpsites.to_crs(epsg=32632)
roads_utm = roads.to_crs(epsg=32632)

wards_utm["area_km2"] = wards_utm.area / 1_000_000
print("\nWard areas (km2):")
print(wards_utm[["ward", "area_km2"]].round(2))

total_road_km = roads_utm.length.sum() / 1000
print(f"\nTotal road length: {round(total_road_km, 2)} km")