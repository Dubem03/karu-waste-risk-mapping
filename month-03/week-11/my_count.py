import geopandas as gpd

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="karuasobagaji").to_crs(epsg=32632)
dumpsites = gpd.read_file("data/processed/karu_dumpsite.gpkg", layer="karu_dumpsite").to_crs(epsg=32632)

joined = gpd.sjoin(
    dumpsites,
    wards[["ward", "geometry"]],
    how="inner",
    predicate="within",
)

counts = joined.groupby("ward").size().rename("dumpsite_count").reset_index()
wards_counted = wards.merge(counts, on="ward", how="left")
wards_counted["dumpsite_count"] = wards_counted["dumpsite_count"].fillna(0).astype(int)

print(wards_counted[["ward", "dumpsite_count"]])
print("Total counted:", wards_counted["dumpsite_count"].sum(), "of", len(dumpsites))