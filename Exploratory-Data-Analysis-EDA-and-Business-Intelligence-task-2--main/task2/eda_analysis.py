import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("sales_data.csv")

print("----- DATA PREVIEW -----")
print(df.head())

print("\n----- DATA INFO -----")
print(df.info())

print("\n----- STATISTICS -----")
print(df.describe())

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# -------------------------
# Univariate Analysis
# -------------------------

# Category Distribution
df['category'].value_counts().plot(kind='bar')
plt.title("Category Distribution")
plt.show()

# Revenue Distribution
df['revenue'].hist()
plt.title("Revenue Distribution")
plt.show()

# -------------------------
# Multivariate Analysis
# -------------------------

# Marketing vs Revenue
sns.scatterplot(x='marketing_spend', y='revenue', data=df)
plt.title("Marketing vs Revenue")
plt.show()

# Correlation Heatmap
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

# -------------------------
# Group Analysis
# -------------------------

print("\n----- REVENUE BY CATEGORY -----")
print(df.groupby('category')['revenue'].sum())

# Monthly trend
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.month

print("\n----- MONTHLY REVENUE -----")
print(df.groupby('month')['revenue'].sum())