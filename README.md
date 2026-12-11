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