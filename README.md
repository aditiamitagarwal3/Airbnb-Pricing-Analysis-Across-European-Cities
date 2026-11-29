Airbnb Pricing Across European Cities
Overview
This project investigates how Airbnb prices vary across 10 European cities, with a detailed comparison of Amsterdam, London and Athens as premium, mid-tier and budget-friendly markets. The central research question is whether similar pricing patterns emerge across cities with different levels of affordability.

Dataset
The analysis covers Amsterdam, Athens, Barcelona, Berlin, Budapest, Lisbon, London, Paris, Rome and Vienna. Variables include listing prices, distance to the city centre and metro stations, superhost and business status, cleanliness ratings and guest satisfaction.

Methodology
Data preparation: Combined city-level datasets for comparative analysis.
Exploratory analysis: Used box plots to examine price distributions, dispersion and outliers, and selected three representative markets.
Geospatial visualisation: Compared maps of listing prices and distance from city centres.
Regression trend analysis: Examined the association between metro accessibility and listing prices.
Host segmentation: Compared average prices across superhost, business and other listings.
Guest experience: Compared cleanliness and satisfaction ratings with accommodation prices.
Key findings
Amsterdam exhibited higher prices, London showed greater pricing diversity, and Athens offered more affordable accommodation.
Listings nearer city centres and metro stations generally had higher prices across the three selected cities.
Superhost and business listings generally showed price premiums, although the patterns varied by market.
Higher prices did not necessarily correspond to higher guest satisfaction. Athens maintained strong cleanliness and satisfaction ratings despite lower prices.
Economic interpretation
The observed location premiums are consistent with urban economic principles: accessibility and proximity to amenities may contribute to accommodation value. Host characteristics may also be associated with perceived reliability and pricing differences.

Tools and skills
Python, exploratory data analysis, data visualisation, geospatial analysis, regression trend analysis, economic interpretation and data storytelling.

Project materials
The project includes Python-generated visualisations and an MP4 presentation explaining the methodology and findings. Refer to the repository's available source files and supporting materials for the implementation.

Limitations
The detailed comparison focuses on three of the ten cities.
The analysis identifies associations rather than causal effects.
Differences in listing characteristics, seasonality and local market conditions may influence the observed patterns.
The findings describe the dataset analysed and should not be interpreted as current market prices.
Conclusion
Despite differences in affordability, Amsterdam, London and Athens exhibit broadly similar pricing patterns. Location, transport accessibility and host characteristics emerge as important factors associated with Airbnb prices, while guest satisfaction is not necessarily proportional to price.

Authorship
Completed as an academic data visualisation project at FLAME University. Credit belongs to the original project contributors. Third-party data remains subject to its original terms.

Implementation and reproducibility
The main script is final_code.py. It loads ten city CSVs, adds city identifiers, concatenates the datasets, removes duplicate and entirely empty rows, and produces interactive charts and maps.

Installation and execution
Install Python 3 and the required packages:

python3 -m pip install pandas numpy matplotlib seaborn plotly folium
Place final_code.py and the following CSV files in the same directory, then run the command from that directory:

amsterdam.csv  athens.csv  barcelona.csv  berlin.csv  budapest.csv
lisbon.csv     london.csv  paris.csv      rome.csv    vienna.csv
python3 final_code.py
Required dataset columns include realSum, guest_satisfaction_overall, cleanliness_rating, room_type, host_is_superhost, biz, lat, lng and metro_dist.

Visualisation outputs
Plotly price box plots, grouped bar charts, faceted scatter plots, violin plots and animated city-by-city box plots.
Seaborn linear regression trendlines for metro distance versus price.
Folium interactive maps using Haversine distances to city centres and a shared price colour scale.
Seven HTML maps saved beside the script: airbnb_europe_map.html, and airbnb_<city>_map.html and airbnb_<city>_distance_map.html for Amsterdam, Athens and London.
Implementation notes
The script uses the macOS open command to launch HTML maps. On other operating systems, remove or replace those calls and open the generated HTML files manually.
Maps use the original city dataframes, whereas most statistical charts use the cleaned combined dataset.
The script labels prices as USD and metro distances as metres; confirm these units against the original dataset documentation before interpreting absolute values.
Regression plots are descriptive, univariate fits rather than controlled causal models. Some plot axes and map colour scales are capped for readability.




