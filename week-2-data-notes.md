# Data Notes

## Karu LGA Boundary & Selected Wards
- **Source:** GRID3 Nigeria Geospatial Data (`https://grid3.org/geospatial-data-nigeria`)
- **Dataset:** Nigeria administrative boundaries (clipped to Karu, Aso-Kodape, and Bagaji-Agada wards in `data/processed/karu_aso_bagaji.gpkg`, layer `karuasobagaji`)
- **Study area:** Karu Local Government Area, Nasarawa State
- **Geometry:** Polygon (`EPSG:32632`)
- **Purpose:** Defines the boundary of the study area and provides the spatial extent for extracting and analysing other datasets.
- **Coverage:** The layer covers the Karu LGA study area and the three target wards (`Karu`, `Aso-Kodape`, and `Bagaji-Agada`).

## Settlement Locations
- **Source:** GRID3 Nigeria Geospatial Data (`https://grid3.org/geospatial-data-nigeria`)
- **Dataset:** Nigeria settlement locations (clipped to `data/processed/karu_aso_bagaji_settlement.gpkg`)
- **Study area:** Karu, Aso-Kodape, and Bagaji-Agada wards, Karu LGA, Nasarawa State
- **Geometry:** Point / Polygon centroids (standardized to `EPSG:32632` in the Month 3 pipeline)
- **Purpose:** Shows the distribution of settlements within the study area and quantifies total settlements and settlements exposed within a `1,000 m` buffer of waste disposal locations.
- **Coverage:** Settlement locations are distributed across the three wards, although completeness depends on the GRID3 source dataset.

## Waste Disposal Sites
- **Source:** Baseline Survey and Field Observation of Waste Management in Karu LGA, Nasarawa State, Nigeria (ResearchGate) / Field verification (`data/raw/karu_dumpsite.csv`)
- **Dataset type:** Waste observation/dumpsite locations
- **Number of observations:** 98
- **Geometry:** Point (`EPSG:4326` on CSV load, reprojected to `EPSG:32632`)
- **Purpose:** Represents observed waste disposal locations and serves as the main hazard dataset for proximity buffering (`250 m`, `500 m`, `1,000 m`, and `2,000 m`).
- **Coverage:** Contains 98 observed waste disposal locations across Karu LGA (some fall outside the three selected wards and are flagged automatically by the pipeline quality check).
- **Data quality note:** Locations represent observed sites and should not automatically be interpreted as every waste disposal site existing in Karu LGA.

## Ward Population Table *(Added in Month 3)*
- **Source:** Demographic reference table (`data/raw/karu_wards_population.csv`)
- **Dataset type:** Tabular CSV
- **Purpose:** Provides ward-level population figures joined to `karu_aso_bagaji.gpkg` using normalized ward names (`clean_name()`).
- **Coverage:** Covers Karu, Aso-Kodape, and Bagaji-Agada wards.

## Digital Elevation Model (DEM) & NDVI Rasters *(Added in Month 3)*
- **Sources:**
  - `data/raw/my_dem.tif`: Digital Elevation Model (DEM) covering the study area.
  - `data/processed/my_ndvi.tif`: Normalized Difference Vegetation Index (NDVI) raster derived from Landsat 8 Level-2 surface reflectance in Week 12.
- **Purpose:** Used in `zonal_mean()` to extract mean elevation (`mean_elev_m`) and mean vegetation cover (`mean_ndvi`) for each ward.
- **Data quality note:** Polygons are reprojected on the fly into each raster's native CRS during masking, and nodata pixels are excluded from mean calculations.

## OpenStreetMap Features
- **Source:** OpenStreetMap (`https://www.openstreetmap.org/`, extracted via QuickOSM)
- **Study area:** Karu LGA
- **Geometry:** Depends on the OSM feature queried
- **Purpose:** Provides supporting geographic information such as roads, waterways, and other mapped features.
- **Coverage & quality note:** OpenStreetMap coverage is not uniform; missing OSM features indicate they have not been mapped rather than being absent on the ground.

## Data Inspection & Automated Validation
- **Week 2 manual inspection (QGIS):** Checked feature counts, attribute field names, data types, null values, geometry types, spatial coverage, and attribute-to-map feature selection.
- **Month 3 automated pipeline checks (`ward_tools.py` & `pipeline.py`):**
  - `load_layer()` verifies every vector input is non-empty and has a valid CRS before processing.
  - `load_points_from_csv()` normalizes mixed-case coordinate headers (`Dumpsite`, `Latitude`, `Longitude`) in memory and drops missing coordinates.
  - `prepare()` reprojects all vector layers into **EPSG:32632** (UTM Zone 32N), repairs invalid geometries with `make_valid()`, and converts any polygonal settlement features to centroids.
  - `check()` verifies that all dumpsites within the selected wards are counted once, area percentages stay within `0–100%`, and `exposed_settlements` never exceeds total `settlements`.

## Coverage and Limitations
- The Karu LGA and selected ward boundaries provide the main spatial extent of the project.
- The 98 observed waste disposal locations serve as the core point hazard dataset, while GRID3 settlement data quantifies settlement distribution and buffer exposure.
- Straight-line Euclidean buffers (`250 m`, `500 m`, `1,000 m`, `2,000 m`) and ward-level summaries do not model terrain slope, surface runoff pathways, groundwater flow, wind direction, or waste volume differences across sites.
- OpenStreetMap completeness varies by area; unmapped features should not be interpreted as absent on the ground.

## Data Management
- **Raw downloaded datasets:** `data/raw/` (`karu_dumpsite.csv`, `karu_wards_population.csv`, `my_dem.tif`)
- **Processed & clipped datasets:** `data/processed/` (`karu_aso_bagaji.gpkg`, `karu_aso_bagaji_settlement.gpkg`, `my_ndvi.tif`)
- **Month 3 pipeline outputs:** `month-03/week-14/outputs/` (`karu_ward_indicators.gpkg`, `karu_ward_indicators.csv`, `karu_dumpsite_exposure_map.png`, `pipeline.log`)
