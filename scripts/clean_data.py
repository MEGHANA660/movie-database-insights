import pandas as pd
import numpy as np

df = pd.read_csv("data/movies.csv")

df = df.drop_duplicates()

df['revenue'] = df['revenue'].fillna(0)
df['budget'] = df['budget'].fillna(0)
df['vote_average'] = df['vote_average'].fillna(df['vote_average'].mean())

def extract_genre(x):
    try:
        return eval(x)[0]['name']
    except:
        return "Unknown"

df['main_genre'] = df['genres'].apply(extract_genre)

df['profit'] = df['revenue'] - df['budget']

df.to_csv("data/movies_cleaned.csv", index=False)
print("Cleaned dataset saved!")
