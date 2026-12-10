from pathlib import Path
import numpy as np
import rasterio

landsat_dir = Path("data/raw/landsat")
scene_prefix = "LC08_L2SP_188054_20250128"

red_matches = sorted(landsat_dir.glob(f"{scene_prefix}*SR_B4.TIF")) + sorted(landsat_dir.glob(f"{scene_prefix}*SR_B4.tif"))
nir_matches = sorted(landsat_dir.glob(f"{scene_prefix}*SR_B5.TIF")) + sorted(landsat_dir.glob(f"{scene_prefix}*SR_B5.tif"))

if not red_matches or not nir_matches:
    raise FileNotFoundError(
        f"Could not find SR_B4 and SR_B5 files for {scene_prefix} in {landsat_dir}. "
        f"Available LC08 files: {[p.name for p in sorted(landsat_dir.glob('LC08*'))]}"
    )

red_path = red_matches[0]
nir_path = nir_matches[0]
out_path = Path("data/processed/my_ndvi.tif")

with rasterio.open(red_path) as src:
    red_raw = src.read(1).astype("float32")
    profile = src.profile

with rasterio.open(nir_path) as src:
    nir_raw = src.read(1).astype("float32")

if red_raw.shape != nir_raw.shape:
    raise ValueError(f"Band shape mismatch: Red {red_raw.shape} vs NIR {nir_raw.shape}")

valid = (red_raw > 0) & (nir_raw > 0)
red = red_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.2

ndvi = np.full(red.shape, -9999, dtype="float32")
total = nir + red
ok = valid & (total != 0)
ndvi[ok] = (nir[ok] - red[ok]) / total[ok]

print("NDVI range:", round(float(ndvi[ok].min()), 3), "to", round(float(ndvi[ok].max()), 3))
print("Mean NDVI:", round(float(ndvi[ok].mean()), 3))

profile.update(dtype="float32", nodata=-9999, count=1)
with rasterio.open(out_path, "w", **profile) as dst:
    dst.write(ndvi, 1)

print(f"Saved {out_path}")