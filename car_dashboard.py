import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("🚗 Car Sales Data Dashboard")

# load data
df = pd.read_csv("car_prices.csv")

st.subheader("Dataset Preview")
st.write(df.head())

# dataset info
st.subheader("Dataset Shape")
st.write(df.shape)

# Selling Price Distribution
st.subheader("Selling Price Distribution")

fig, ax = plt.subplots()
sns.histplot(df['sellingprice'], bins=50, ax=ax)
st.pyplot(fig)

# Top Car Brands
st.subheader("Top 10 Car Brands")

top_make = df['make'].value_counts().head(10)

fig2, ax2 = plt.subplots()
top_make.plot(kind='bar', ax=ax2)
st.pyplot(fig2)

# Odometer vs Selling Price
st.subheader("Odometer vs Selling Price")

fig3, ax3 = plt.subplots()
sns.scatterplot(x=df['odometer'], y=df['sellingprice'], ax=ax3)
st.pyplot(fig3)

# Correlation Heatmap
st.subheader("Correlation Heatmap")

corr = df[['sellingprice','odometer','condition','mmr','year']].corr()

fig4, ax4 = plt.subplots()
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax4)

st.pyplot(fig4)