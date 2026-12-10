import geopandas as gpd

print(gpd.list_layers("data/processed/karu_aso_bagaji.gpkg"))

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="wards")
print(wards.head())
print("Rows and columns:", wards.shape)
print(wards.geom_type.value_counts())
print("CRS:", wards.crs)
print("Bounds:", wards.total_bounds)