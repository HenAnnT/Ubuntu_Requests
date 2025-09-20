# ===========================================
# 📊 Data Analysis with Pandas & Matplotlib
# Dataset: Iris (from sklearn.datasets)
# ===========================================

# Task 1: Load and Explore the Dataset
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

print("=== Task 1: Load and Explore the Dataset ===")

try:
    # Load Iris dataset
    iris = load_iris(as_frame=True)
    df = iris.frame  # DataFrame version
    
    # Add species column with proper labels
    df['species'] = df['target'].map(dict(enumerate(iris.target_names)))

    # Show first few rows
    print("\n🔹 First 5 rows:")
    print(df.head())

    # Info
    print("\n🔹 Dataset Info:")
    print(df.info())

    # Missing values
    print("\n🔹 Missing values:")
    print(df.isnull().sum())

    # (No missing values in Iris, but handling step shown)
    df = df.dropna()

except FileNotFoundError:
    print("❌ Dataset file not found.")
except Exception as e:
    print(f"❌ An error occurred: {e}")


# Task 2: Basic Data Analysis
print("\n=== Task 2: Basic Data Analysis ===")

# Summary statistics
print("\n🔹 Summary statistics:")
print(df.describe())

# Group by species
print("\n🔹 Average petal length per species:")
print(df.groupby("species")["petal length (cm)"].mean())

# Observation example
print("\n✅ Observations:")
print("- Setosa has noticeably shorter petals compared to Versicolor and Virginica.")
print("- Virginica tends to have the largest measurements overall.")


# Task 3: Data Visualization
print("\n=== Task 3: Data Visualization ===")

# 1. Line Chart (not time series, but cumulative sepal length as an example)
df["cumulative_sepal_length"] = df["sepal length (cm)"].cumsum()
plt.figure(figsize=(8,5))
plt.plot(df.index, df["cumulative_sepal_length"], label="Cumulative Sepal Length", color="blue")
plt.title("Line Chart: Cumulative Sepal Lengths")
plt.xlabel("Index")
plt.ylabel("Cumulative Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar Chart (average petal length per species)
plt.figure(figsize=(6,4))
sns.barplot(x="species", y="petal length (cm)", data=df, ci=None, palette="Set2")
plt.title("Bar Chart: Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.figure(figsize=(6,4))
plt.hist(df["sepal width (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Histogram: Sepal Width Distribution")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (sepal length vs petal length)
plt.figure(figsize=(6,4))
sns.scatterplot(
    x="sepal length (cm)", 
    y="petal length (cm)", 
    hue="species", 
    data=df, 
    palette="Set1"
)
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()
