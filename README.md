# My GeoDev Lab Africa project

Which settlements within Karu, Aso-Kodupe and Bagaji-Agada wards of Karu Local Government Area, Nasarawa State, are potentially exposed to environmental risks associated with waste disposal sites?

This project uses geospatial and environmental datasets, including waste disposal site locations, settlement data, population data, rivers and waterways, elevation, slope, land use/land cover, rainfall, geological data, and soil information to assess potential environmental risks associated with waste disposal sites and their proximity to settlements within the three selectead wards.

The project applies GIS-based spatial analysis, including proximity and buffer analysis, to examine the spatial relationship between waste disposal sites and settlements and identify areas of potential environmental exposure. Built over twelve months with GeoDev Lab Africa, Cohort One.

See `project-brief.md` for the full project brief.

## Month 2: Preparation of environment and early python 
- Week-5: I setup python, vs code and the terminal. hello.py runs.

- Week-6: I setup the python project environment using uv, installing and managing pandas and geopandas, and understanding project dependencies through pyproject.toml and uv.lock. I learned how to manage python packages, run scripts and maintain a reproducible development environment. 

- Week 7: I ran analyse.py that reads wards.csv, it also converts each area and classifies each ward.

- Week 8: inspect_data.py summarises number of rows in my Karu Dumpsite data.csv data.

- Week 9: I Created "summary.py" to summarise and analyse data from the previous weeks. The script builds on my Python skills by combining data inspection, calculations, and summary outputs to better understand the dataset.

- Month 2 Reflection: This month, I finally understood how Python functions, data processing, and returning values work together to produce useful results. I am still improving my understanding of how to structure more complex scripts and interpret errors when debugging. My capstone project has shown me that the Month 1 data is not just a collection of records but a useful resource for identifying patterns, comparing information, and understanding waste-disposal conditions across wards in Karu LGA. Overall, Month 2 has improved my confidence in using Python to transform raw data into meaningful information.

## Month 3: Geospatial Python Automation
- Week 10: GeoPandas. Loaded, checked, joined, and mapped my karuasobagaji and karu_dumpsite layers in code, creating karu_aso_bagaji.gpkg and karu_dumpsite.gpkg (from karu_dumpsite.csv) along with My_map.png.
- Week 11: CRS and spatial operations,  Checked and reprojected karuasobagaji, karu_dumpsite, and my_roads to EPSG:32632, counted dumpsites per ward, ran multi-distance buffers (250 m–2,000 m) and reach analysis, validated geometries, and saved my_reach_map.png. Using straight-line (Euclidean) buffers around dumpsite points in EPSG:32632 simplifies real-world exposure and proximity because it ignores actual road networks, terrain or physical barriers, and the spatial footprint/boundary extent of each dumpsite rather than treating it as a single point; additionally, ward-level counts and centroids do not capture exact household or building-level distribution across Karu, Aso-Kodape, and Bagaji-Agada.
- Week 12: Raster inspection, NDVI, and zonal statistics. Inspected my_dem.tif (confirming whether width * pixel_width matched right - left: [YES/NO]), computed NDVI from Landsat 8 scene LC08_L2SP_188054_20250128 (acquired 2025-01-28, cloud cover [XX%]) into data/processed/my_ndvi.tif, ran zonal mean NDVI per ward in karuasobagaji (month-03/week-12/my_zonal_ndvi.csv, showing [summarize what the ward mean NDVI values suggest, e.g., higher vegetation in outer/less built-up wards vs. lower values in denser areas]), and plotted month-03/week-12/my_map.png.
- Week 13: Batch processing. my_batch.py processes ward waste-point CSVs (dumpsite, latitude, longitude, normalizing lat/long in karu.csv) into EPSG:32632 GeoPackages for every file in a folder and logs each run[span_3](start_span)[span_3](end_span).
- Week 14: Pipeline. One command builds dumpsite exposure and environmental indicators for Karu, Aso-Kodape, and Bagaji-Agada wards.
### Month 3 reflection
Geospatial Python and automation
## The question
Which settlements within Karu, Aso-Kodape, and Bagaji-Agada wards of Karu Local Government Area, Nasarawa State, are potentially exposed to environmental risks associated with waste disposal sites?
## What the pipeline does
The pipeline runs five reproducible stages (load, prepare, analyse, check, and export) across a reusable module (ward_tools.py) and a main script (pipeline.py). It loads the ward polygons, settlement features (data/processed/karu_aso_bagaji_settlement.gpkg), waste disposal site coordinates, ward population table, DEM, and NDVI rasters; reprojects all vector layers into EPSG:32632 (UTM Zone 32N) with repaired geometries (and point centroids for any non-point settlement features); and computes ward area (area_km2), dumpsite counts (dumpsites), total and 1000 m-buffered exposed settlement counts (settlements, exposed_settlements), nearest dumpsite distance (nearest_km), percentage of ward area within 1 km (pct_within_1km), mean elevation (mean_elev_m), mean NDVI (mean_ndvi), and joined population before running automated quality checks and exporting a GeoPackage, CSV summary table, buffer proximity map, and execution log.
## How to run it
1. Clone the repository and run uv sync to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: uv run month-03/week-14/pipeline.py
## Inputs
| File | Source | Notes |
|---|---|---|
| data/processed/karu_aso_bagaji.gpkg | Study area boundary dataset | Polygon layer (karuasobagaji) covering Karu, Aso-Kodape, and Bagaji-Agada wards in EPSG:32632 |
| data/processed/karu_aso_bagaji_settlement.gpkg | Settlement dataset | Settlement layer reprojected to EPSG:32632 and evaluated for total and 1000 m-buffered exposure |
| data/raw/karu_dumpsite.csv | Field verification / waste site inventory | Waste disposal site coordinates (Dumpsite, Latitude, Longitude), normalized in memory and assigned EPSG:4326 |
| data/raw/karu_wards_population.csv | Demographic reference table | Ward population figures joined by cleaned ward name |
| data/raw/my_dem.tif | Digital Elevation Model (DEM) | Elevation raster used for zonal mean elevation (mean_elev_m) |
| data/processed/my_ndvi.tif | Week 12 Landsat 8 Level-2 workflow | NDVI raster used for zonal mean vegetation index (mean_ndvi) |
## Outputs
| File | What it holds |
|---|---|
| month-03/week-14/outputs/karu_ward_indicators.gpkg | Spatial polygon layer (ward_indicators) in EPSG:32632 with all calculated exposure and environmental attributes |
| month-03/week-14/outputs/karu_ward_indicators.csv | Non-spatial tabular summary of all ward indicators, including settlement and exposed settlement counts |
| month-03/week-14/outputs/karu_dumpsite_exposure_map.png | Buffer proximity map (2000 m, 1000 m, 500 m, 250 m) clipped to the wards with settlements and dumpsites overlaid |
| month-03/week-14/outputs/pipeline.log | Timestamped execution log recording input counts, CRS reprojection, quality checks, and runtime |
## Findings
Across Karu, Aso-Kodape, and Bagaji-Agada wards, [total_settlements] settlements and [total_dumpsites] waste disposal sites were evaluated, with [total_exposed] settlements falling within 1000 m of a waste disposal site. [Ward with highest exposure] recorded the highest exposure with [exposed_settlements] of [settlements] settlements within 1 km and [pct_within_1km]% of ward area within 1 km ([nearest_km] km nearest distance, population [population]), followed by [Ward 2] ([exposed_settlements] of [settlements] settlements, [pct_within_1km]%) and [Ward 3] ([exposed_settlements] of [settlements] settlements, [pct_within_1km]%). Mean elevation spans [min_elev] m to [max_elev] m and mean NDVI spans [min_ndvi] to [max_ndvi], showing how clustered settlements along major corridors and lower-vegetation pockets face closer proximity to dumpsites.
## Limitations
Ward-level summaries and straight-line Euclidean buffers (250 m, 500 m, 1000 m, 2000 m) do not capture actual leachate pathways along surface drainage or fractured bedrock, prevailing wind dispersion, seasonal waste volume fluctuations, or household-level vulnerability within each settlement.
## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline