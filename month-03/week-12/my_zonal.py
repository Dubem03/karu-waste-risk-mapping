import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

raster_path = "data/processed/my_ndvi.tif"
wards_path = "data/processed/karu_aso_bagaji.gpkg"
csv_out = "month-03/week-12/my_zonal_ndvi.csv"

with rasterio.open(raster_path) as src:
    wards = gpd.read_file(wards_path, layer="karuasobagaji").to_crs(src.crs)
    means = []
    for geom in wards.geometry:
        try:
            cells, _ = mask(src, [geom], crop=True, filled=False)
            valid_cells = cells.compressed()
            means.append(float(valid_cells.mean()) if valid_cells.size > 0 else np.nan)
        except ValueError:
            means.append(np.nan)

wards["mean_ndvi"] = np.round(means, 3)
summary = wards[["ward", "mean_ndvi"]]
print(summary)
summary.to_csv(csv_out, index=False)
print(f"Saved {csv_out}")