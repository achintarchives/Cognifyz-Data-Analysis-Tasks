import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Load Dataset
# ---------------------------
df = pd.read_csv("your_file.csv")   # change filename

# ---------------------------
# Task 1: Top Cuisines
# ---------------------------
cuisine_counts = df['Cuisines'].value_counts()
top3 = cuisine_counts.head(3)
total = len(df)
percentages_top3 = (top3 / total) * 100

print("Top 3 cuisines:\n", top3)
print("\nPercentages:\n", percentages_top3)

# ---------------------------
# Task 2: City Analysis
# ---------------------------
city_counts = df['City'].value_counts()
top_city = city_counts.idxmax()
top_city_count = city_counts.max()

avg_rating_city = df.groupby('City')['Aggregate rating'].mean()
best_rated_city = avg_rating_city.idxmax()
best_avg_rating = avg_rating_city.max()

print("\nCity with most restaurants:", top_city, top_city_count)
print("\nAverage rating per city:\n", avg_rating_city)
print("\nHighest-rated city:", best_rated_city, best_avg_rating)

# ---------------------------
# Task 3: Price Range Distribution
# ---------------------------
price_counts = df['Price range'].value_counts().sort_index()
percentages_price = (price_counts / total) * 100

print("\nPrice range counts:\n", price_counts)
print("\nPrice range percentages:\n", percentages_price)

plt.bar(price_counts.index.astype(str), price_counts.values)
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.title("Distribution of Price Ranges")
plt.show()

# ---------------------------
# Task 4: Online Delivery
# ---------------------------
delivery_counts = df['Has Online delivery'].value_counts()
delivery_yes = delivery_counts.get("Yes", 0)
percentage_yes = (delivery_yes / total) * 100

avg_with_delivery = df[df['Has Online delivery'] == "Yes"]['Aggregate rating'].mean()
avg_without_delivery = df[df['Has Online delivery'] == "No"]['Aggregate rating'].mean()

print("\nOnline delivery counts:\n", delivery_counts)
print("\nPercentage offering online delivery:", percentage_yes)
print("\nAvg rating WITH delivery:", avg_with_delivery)
print("Avg rating WITHOUT delivery:", avg_without_delivery)

# ---------------------------
# Task 5: Rating Distribution
# ---------------------------
rating_counts = df['Aggregate rating'].value_counts().sort_index()
most_common_rating = rating_counts.idxmax()
most_common_rating_count = rating_counts.max()

avg_votes = df['Votes'].mean()

print("\nRating counts:\n", rating_counts)
print("\nMost common rating:", most_common_rating, most_common_rating_count)
print("\nAverage votes:", avg_votes)

# ---------------------------
# Task 6: Cuisine Combinations
# ---------------------------
combo_counts = df['Cuisines'].value_counts()
top_combos = combo_counts.head(10)

combo_ratings = df.groupby('Cuisines')['Aggregate rating'].mean()
highest_rated_combos = combo_ratings.sort_values(ascending=False).head(10)

print("\nTop cuisine combinations:\n", top_combos)
print("\nHighest-rated combinations:\n", highest_rated_combos)

# ---------------------------
# Task 7: Geographic Scatter Plot
# ---------------------------
plt.figure(figsize=(10,6))
plt.scatter(df['Longitude'], df['Latitude'], s=5)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Restaurant Locations")
plt.show()

# ---------------------------
# Task 8: Restaurant Chains
# ---------------------------
chain_counts = df['Restaurant Name'].value_counts()
chains = chain_counts[chain_counts > 1]

chain_ratings = df.groupby('Restaurant Name')['Aggregate rating'].mean()
chain_votes = df.groupby('Restaurant Name')['Votes'].mean()

chain_analysis = pd.DataFrame({
    "Count": chain_counts,
    "Average Rating": chain_ratings,
    "Average Votes": chain_votes
})

chain_analysis = chain_analysis.loc[chains.index].sort_values(by="Count", ascending=False)

print("\nTop restaurant chains:\n", chains.head(15))
print("\nChain analysis (top 10):\n", chain_analysis.head(10))

# ---------------------------
# LEVEL 3 — Proxy Review Analysis
# ---------------------------

# 1. Review Length Proxy
df['Review_Length'] = df['Rating text'].astype(str).apply(len)
avg_review_length = df['Review_Length'].mean()

print("\nAverage review length (proxy):", avg_review_length)

# Correlation between review length and rating
corr_len = df['Review_Length'].corr(df['Aggregate rating'])
print("Correlation (length vs rating):", corr_len)

# 2. Sentiment Score Mapping
sentiment_map = {
    "Excellent": 5,
    "Very Good": 4,
    "Good": 3,
    "Average": 2,
    "Poor": 1,
    "Not rated": 0
}

df['Sentiment_Score'] = df['Rating text'].map(sentiment_map)
sent_corr = df['Sentiment_Score'].corr(df['Aggregate rating'])

print("Correlation (sentiment vs rating):", sent_corr)

# ---------------------------
# Task: Votes Analysis
# ---------------------------
max_votes_row = df.loc[df['Votes'].idxmax()]
min_votes_row = df.loc[df['Votes'].idxmin()]

corr_votes_rating = df['Votes'].corr(df['Aggregate rating'])

print("\nHighest votes:\n", max_votes_row[['Restaurant Name', 'Votes', 'Aggregate rating']])
print("\nLowest votes:\n", min_votes_row[['Restaurant Name', 'Votes', 'Aggregate rating']])
print("\nCorrelation (votes vs rating):", corr_votes_rating)

# ---------------------------
# Task: Price Range vs Online Delivery & Table Booking
# ---------------------------
df['Online'] = df['Has Online delivery'].apply(lambda x: 1 if x == "Yes" else 0)
df['Table'] = df['Has Table booking'].apply(lambda x: 1 if x == "Yes" else 0)

online_by_price = df.groupby('Price range')['Online'].mean() * 100
table_by_price = df.groupby('Price range')['Table'].mean() * 100

print("\nOnline delivery by price range:\n", online_by_price)
print("\nTable booking by price range:\n", table_by_price)
