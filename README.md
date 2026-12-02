# geospatial-data-analysis
Python-based geospatial data analysis featuring coordinate validation, reference dataset matching, geographic enrichment, distance calculation and interactive map visualization.

# Geospatial Data Analysis

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat&logo=jupyter&logoColor=white)
![Folium](https://img.shields.io/badge/Folium-77B829?style=flat)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat)

## Overview

This project explores practical techniques for processing,
validating, analysing and visualising geographic data
using Python.

The main objective is to demonstrate how location-based
datasets can be cleaned, matched against reference data,
enriched with geographic information and visualised
through interactive maps.

The project reflects selected technical skills gained
through my professional experience in location intelligence,
geospatial data processing and data analysis.

## Key Features

- Geographic coordinate validation
- Missing and invalid location detection
- Reference dataset matching
- Matched and unmatched location classification
- Geographic data enrichment
- Great-circle distance calculation
- Interactive geographic map generation
- Exploratory data analysis using Jupyter Notebook
- Automated data validation tests

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing and manipulation |
| NumPy | Numerical operations |
| Folium | Interactive geographic maps |
| Matplotlib | Statistical visualisation |
| Jupyter Notebook | Exploratory data analysis |
| Pytest | Automated testing |

## Workflow Overview

![Geospatial Workflow](assets/workflow.png)

## Dataset

The project uses two small demonstration datasets:

- Reference locations containing approximate city
  coordinates and regional information.
- Synthetic location observations containing valid,
  missing, invalid and unmatched locations.

The datasets are created for demonstration purposes
and do not contain customer or production information.

## Sample Visualizations

### Reference Dataset Matching

![Location Matching](assets/location-matching.png)

### Geographic Coordinate Distribution

![City Coordinates](assets/city-coordinates.png)

These visualizations are illustrative examples using
synthetic data and publicly known geographic information.

## Code Examples

| File | Description |
|---|---|
| coordinate_validation.py | Latitude and longitude validation |
| location_matching.py | Reference dataset matching |
| geographic_enrichment.py | Regional and country enrichment |
| distance_calculation.py | Haversine distance calculation |
| map_visualization.py | Interactive geographic maps |
| geographic_analysis.ipynb | Exploratory data analysis |
| test_geospatial.py | Automated validation tests |

## Installation

Clone the repository:

```bash
git clone https://github.com/AnjumeeJeba/geospatial-data-analysis.git
cd geospatial-data-analysis
pip install -r requirements.txt
```

## Usage

Run individual examples from the repository root:

```bash
python examples/coordinate_validation.py
python examples/location_matching.py
python examples/geographic_enrichment.py
python examples/distance_calculation.py
python examples/map_visualization.py
```

Open the generated city_map.html file in a browser
to explore the interactive map.

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Run the automated tests:

```bash
python -m pytest -v
```

## Professional Experience

Through my professional experience, I have worked with:

- Location intelligence and geospatial datasets
- Origin-destination data matching
- Geographic coordinate processing
- Known and unknown location classification
- Geographic data enrichment
- Python-based data analysis
- Machine learning dataset preparation

This repository demonstrates selected general engineering
concepts through independent examples. Distance calculation
and interactive maps are additional portfolio exercises.

## Disclaimer

This is an independent personal portfolio project
designed to demonstrate general geospatial data processing
and analysis techniques.

All examples use synthetic observations, approximate public
city coordinates and publicly available Python libraries.

No proprietary company source code, customer information,
production datasets, internal APIs or confidential system
configurations are included.

This project is not affiliated with or endorsed by
any employer.
