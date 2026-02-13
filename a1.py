import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb

df = pd.read_csv("Data Science\Lesson 13\country_vaccinations.csv")
print(df.head(10))
print(df.isnull().any())
subset = df.iloc[:5200, :]
plt.figure(figsize=(12,8))
sb.heatmap(subset.isnull(), cbar=False, cmap="viridis")
plt.show()
print(df.head(10))
df.dropna(how="all")
df.fillna(method="bfill")
df.interpolate()
df_dropped = df.dropna()
print(df_dropped)