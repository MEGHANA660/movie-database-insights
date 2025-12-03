import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("../data/movies.csv")

# 2. Show first few rows
print("Preview of dataset:")
print(df.head())

# 3. Check basic stats
print("\nDataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe(include='all'))

# 4. Plot: Distribution of ratings (works only if 'rating' column exists)
if "rating" in df.columns:
    plt.figure(figsize=(8, 5))
    plt.hist(df["rating"], bins=10)
    plt.title("Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Frequency")
    plt.show()

# 5. Plot: Movies per genre (works only if 'genre' column exists)
if "genre" in df.columns:
    plt.figure(figsize=(10, 5))
    df["genre"].value_counts().plot(kind="bar")
    plt.title("Movies per Genre")
    plt.xlabel("Genre")
    plt.ylabel("Count")
    plt.show()
