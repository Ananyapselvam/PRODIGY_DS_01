import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder if not present
os.makedirs("images", exist_ok=True)

# Load dataset
df = pd.read_csv("data/train.csv")

print("Dataset Loaded Successfully")
print(df.head())

# -----------------------------
# Gender Distribution Bar Chart
# -----------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    x='Sex',
    data=df
)

plt.title("Gender Distribution of Titanic Passengers")
plt.xlabel("Gender")
plt.ylabel("Count")

plt.savefig(
    "images/gender_distribution.png",
    dpi=300,
    bbox_inches='tight'
)

plt.show()

# -----------------------------
# Age Distribution Histogram
# -----------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    df['Age'].dropna(),
    bins=20,
    kde=True
)

plt.title("Age Distribution of Titanic Passengers")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.savefig(
    "images/age_distribution.png",
    dpi=300,
    bbox_inches='tight'
)

plt.show()

# -----------------------------
# Basic Insights
# -----------------------------

male_count = len(df[df['Sex'] == 'male'])
female_count = len(df[df['Sex'] == 'female'])

print("\n----- INSIGHTS -----")
print(f"Male Passengers: {male_count}")
print(f"Female Passengers: {female_count}")

print("\nMost passengers belong to the age group between 20 and 40 years.")