import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("titanic.csv")

# Show first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Survival count plot
sns.countplot(x='Survived', data=df)

plt.title("Survival Count")
plt.show()

# Gender survival plot
sns.countplot(x='Sex', hue='Survived', data=df)

plt.title("Gender vs Survival")
plt.show()