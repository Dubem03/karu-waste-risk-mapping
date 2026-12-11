"""Month 3 pipeline: settlement and ward dumpsite exposure analysis for Karu LGA.

Run from the root of your repository:
    uv run month-03/week-14/pipeline.py
"""

import logging
import time
from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import ward_tools as wt

# ---------- settings: Karu LGA waste exposure analysis ----------
WARDS = Path("data/processed/karu_aso_bagaji.gpkg")
WARDS_LAYER = "karuasobagaji"
SETTLEMENTS = Path("data/processed/karu_aso_bagaji_settlement.gpkg")
SETTLEMENTS_LAYER = None
DUMPSITES_CSV = Path("data/raw/karu_dumpsite.csv")
POPULATION_CSV = Path("data/raw/karu_wards_population.csv")
DEM = Path("data/raw/my_dem.tif")
NDVI = Path("data/processed/my_ndvi.tif")
WORKING_CRS = "EPSG:32632"
BUFFER_M = 1000
OUT_DIR = Path("month-03/week-14/outputs")
# ----------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")


def load():
    """Read every Karu input and report how many rows each one has."""
    wards = wt.load_layer(WARDS, WARDS_LAYER)
    settlements = wt.load_layer(SETTLEMENTS, SETTLEMENTS_LAYER)
    dumpsites = wt.load_points_from_csv(DUMPSITES_CSV)
    population = pd.read_csv(POPULATION_CSV)
    log.info(
        "Loaded %d wards, %d settlements, %d dumpsites, %d population rows",
        len(wards),
        len(settlements),
        len(dumpsites),
        len(population),
    )
    return wards, settlements, dumpsites, population


def prepare(wards, settlements, dumpsites):
    """Put vector layers in EPSG:32632 with valid geometry and point centroids."""
    wards = wt.prepare(wards, WORKING_CRS)
    settlements = wt.prepare(settlements, WORKING_CRS)
    dumpsites = wt.prepare(dumpsites, WORKING_CRS)

    non_points = ~settlements.geometry.geom_type.isin(["Point", "MultiPoint"])
    if non_points.any():
        settlements = settlements.copy()
        settlements.loc[non_points, "geometry"] = settlements.loc[non_points].centroid

    log.info("Reprojected everything to %s", WORKING_CRS)
    return wards, settlements, dumpsites


def analyse(wards, settlements, dumpsites, population):
    """Compute settlement exposure, dumpsite reach, and environmental indicators."""
    wards["area_km2"] = (wards.area / 1_000_000).round(2)
    wards = wt.count_points(wards, dumpsites, "ward", "dumpsites")
    wards = wt.count_points(wards, settlements, "ward", "settlements")
    wards = wt.count_nearby_points(
        wards, settlements, dumpsites, BUFFER_M, "ward", "exposed_settlements"
    )
    wards = wt.nearest_distance_km(wards, dumpsites, "nearest_km")
    wards = wt.percent_within(wards, dumpsites, BUFFER_M, "pct_within_1km")
    wards = wt.zonal_mean(wards, DEM, "mean_elev_m", decimals=1)
    wards = wt.zonal_mean(wards, NDVI, "mean_ndvi", decimals=3)

    pop_ward_col = "ward" if "ward" in population.columns else population.columns[0]
    pop_val_col = next(
        (c for c in population.columns if "pop" in c.lower()),
        population.columns[1],
    )

    wards["join_key"] = wards["ward"].apply(wt.clean_name)
    population["join_key"] = population[pop_ward_col].apply(wt.clean_name)
    wards = wards.merge(
        population[["join_key", pop_val_col]].rename(columns={pop_val_col: "population"}),
        on="join_key",
        how="left",
    )
    matched = wards["population"].notna().sum()
    if matched < len(wards):
        log.warning("Population matched only %d of %d wards", matched, len(wards))

    wards = wards.drop(columns="join_key")
    log.info("Analysis complete")
    return wards


def check(wards, dumpsites):
    """Test results against things that must be true, and warn if not."""
    counted = wards["dumpsites"].sum()
    if counted != len(dumpsites):
        outside = len(dumpsites) - counted
        log.warning("%d dumpsites fall outside the selected wards", outside)
    else:
        log.info("Check passed: all %d dumpsites counted once", counted)

    pct = wards["pct_within_1km"]
    if ((pct < 0) | (pct > 100)).any():
        log.warning("Some percentages are outside 0 to 100")
    else:
        log.info("Check passed: every percentage is between 0 and 100")

    if (wards["exposed_settlements"] > wards["settlements"]).any():
        log.warning("Some wards have more exposed settlements than total settlements")
    else:
        log.info("Check passed: exposed settlements never exceed total settlements")


def export(wards, settlements, dumpsites):
    """Write the GeoPackage, CSV table, and buffer proximity map into outputs."""
    wards.to_file(OUT_DIR / "karu_ward_indicators.gpkg", layer="ward_indicators")
    table = wards.drop(columns="geometry")
    table.to_csv(OUT_DIR / "karu_ward_indicators.csv", index=False)

    wards_union = wards.union_all()
    rings = [
        (2000, "#74C476", "1km-2km"),
        (1000, "#31A354", "500m-1km"),
        (500, "#FECC5C", "250m-500m"),
        (250, "#E31A1C", "0m-250m"),
    ]

    fig, ax = plt.subplots(figsize=(8, 8))
    wards.plot(ax=ax, color="#F7F7F7", edgecolor="#222222", linewidth=1.2)

    for dist_m, color, label in rings:
        ring_geom = dumpsites.buffer(dist_m).union_all().intersection(wards_union)
        if not ring_geom.is_empty:
            gpd.GeoSeries([ring_geom], crs=WORKING_CRS).plot(
                ax=ax, color=color, alpha=0.85, edgecolor="none", label=label
            )

    wards.boundary.plot(ax=ax, color="#111111", linewidth=1.3)
    settlements.plot(ax=ax, color="#FFFFFF", edgecolor="#444444", markersize=6, alpha=0.8)
    dumpsites.plot(ax=ax, color="#0B1F33", marker="^", markersize=22, label="Active Dumpsite")

    ax.set_title("Waste Dumpsite Buffer Proximity in Karu, Aso-Kodape & Bagaji-Agada")
    ax.legend(loc="lower right", frameon=True)
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "karu_dumpsite_exposure_map.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    log.info("Wrote outputs to %s", OUT_DIR)


def main():
    """Run the five pipeline stages in order."""
    start = time.perf_counter()
    wards, settlements, dumpsites, population = load()
    wards, settlements, dumpsites = prepare(wards, settlements, dumpsites)
    wards = analyse(wards, settlements, dumpsites, population)
    check(wards, dumpsites)
    export(wards, settlements, dumpsites)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)


if __name__ == "__main__":
    main()