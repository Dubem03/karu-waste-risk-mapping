import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

with rasterio.open("data/raw/dem.tif") as src:
    print("DEM CRS:", src.crs)
    print("DEM bounds:", src.bounds)

    wards = gpd.read_file(
        "data/processed/wards.gpkg",
        layer="wards",
    ).to_crs(src.crs)
    print("Wards bounds (in DEM CRS):", wards.total_bounds)

    means = []
    for geom in wards.geometry:
        try:
            cells, _ = mask(src, [geom], crop=True, filled=False)
            valid_cells = cells.compressed()
            means.append(float(valid_cells.mean()) if valid_cells.size > 0 else np.nan)
        except ValueError:
            means.append(np.nan)

wards["mean_elevation_m"] = np.round(means, 1)
print(wards[["ward_name", "mean_elevation_m"]])