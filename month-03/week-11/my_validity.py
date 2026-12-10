import geopandas as gpd

wards = gpd.read_file("data/processed/karu_aso_bagaji.gpkg", layer="karuasobagaji")

invalid_before = int((~wards.is_valid).sum())
print("Invalid geometries before:", invalid_before)

if invalid_before > 0:
    wards["geometry"] = wards.make_valid()
    invalid_after = int((~wards.is_valid).sum())
    print("Invalid geometries after:", invalid_after)
    wards.to_file(
        "data/processed/karu_aso_bagaji_valid.gpkg",
        layer="karuasobagaji",
        driver="GPKG",
    )
else:
    print("No invalid geometries found; no repairs needed.")