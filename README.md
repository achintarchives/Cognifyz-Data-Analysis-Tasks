# Cognifyz-Data-Analysis-Tasks
# Restaurant Dataset Analysis

This project contains a structured analysis of a restaurant dataset, covering multiple dimensions such as cuisines, city distribution, pricing, online delivery availability, ratings, geographic patterns, and proxy-based review sentiment. The analysis is implemented in Python using pandas and matplotlib.

## Overview

The dataset includes the following key fields:

* Restaurant details (name, city, address, locality)
* Coordinates (longitude, latitude)
* Cuisines offered
* Price range and average cost
* Online delivery and table booking availability
* Aggregate rating, rating text, rating color, votes

The analysis is divided into levels based on complexity.

---

## Level 1 Tasks

### 1. Top Cuisines

* Identified the top three most common cuisines.
* Calculated their percentage share in the dataset.

### 2. City Analysis

* Found the city with the highest number of restaurants.
* Calculated average rating per city.
* Identified the city with the highest average rating.

### 3. Price Range Distribution

* Visualized price range distribution using a bar chart.
* Calculated the percentage of restaurants in each price range.

### 4. Online Delivery

* Calculated the percentage offering online delivery.
* Compared ratings of restaurants with and without online delivery.

### 5. Ratings Distribution

* Analyzed frequency of aggregate ratings.
* Identified the most common rating.
* Calculated the average number of votes.

### 6. Cuisine Combinations

* Identified most common cuisine combinations.
* Found combinations with the highest average ratings.

### 7. Geographic Analysis

* Plotted restaurant coordinates using a scatter plot.
* Observed geographic clustering patterns.

### 8. Restaurant Chains

* Identified restaurant chains based on repeated names.
* Analyzed average ratings and votes for major chains.

---

## Level 3 Tasks

### Proxy-Based Review Analysis

The dataset does not contain textual reviews, so *Rating text* and *Rating color* were used as proxies.

#### 1. Sentiment Keywords

Positive: Excellent, Very Good, Good, Dark Green, Green
Negative: Average, Poor (if present), Not rated, Orange, Yellow

#### 2. Review Length (Proxy)

* Defined as character count of the rating text label.
* Average proxy review length: approximately 7 characters.

#### 3. Length-Rating Relationship

* Correlation between proxy length and aggregate rating: moderately negative.

#### 4. Sentiment-Rating Relationship

* Sentiment score mapped from rating text shows strong positive correlation with aggregate rating.

---

## Price Range vs. Services (Online Delivery & Table Booking)

* Mid-range restaurants most frequently offer online delivery.
* Higher-priced restaurants are significantly more likely to offer table booking.

---

## Tools Used

* **Python**
* **pandas** for data manipulation
* **matplotlib** for visualizations

---

## How to Run

1. Place the dataset CSV file in your project directory.
2. Update the file path in the script.
3. Run the analysis blocks in any Python environment (PyCharm, Jupyter, VSCode).

---

## Notes

* The dataset lacks actual review text. All review-based insights are proxy interpretations.
* Geographic visualizations use raw latitude-longitude scatter plots.
* Correlation values were computed using Pearson correlation via pandas.

---

## License

This analysis is intended for academic and learning purposes.
