import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/movies_cleaned.csv")

print(df.groupby("main_genre")["profit"].mean().sort_values(ascending=False))

corr = df['vote_average'].corr(df['revenue'])
print("Correlation:", corr)

plt.scatter(df['vote_average'], df['revenue'])
plt.xlabel("Rating")
plt.ylabel("Revenue")
plt.title("Rating vs Revenue")
plt.show()
