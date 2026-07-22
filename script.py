import pandas as pd

df = pd.read_csv("PostgreSQL_Connection_airport}-data.csv")

# Replace the 'id' column with sequential integers
df["airport_id"] = range(1, len(df) + 1)

df.to_csv("PostgreSQL_Connection_airport}-data_1.csv", index=False)
