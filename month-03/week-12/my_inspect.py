import rasterio

dem_path = "data/raw/my_dem.tif"

with rasterio.open(dem_path) as src:
    print("Width x height:", src.width, "x", src.height)
    print("Bands:", src.count)
    print("Data type:", src.dtypes)
    print("CRS:", src.crs)
    print("Pixel size:", src.res)
    print("Bounds:", src.bounds)
    print("Nodata:", src.nodata)
    print("Transform:")
    print(src.transform)

    calc_width_m = src.width * src.res[0]
    bounds_width_m = src.bounds.right - src.bounds.left
    print(f"Width * res[0]: {calc_width_m:.2f} m | right - left: {bounds_width_m:.2f} m")