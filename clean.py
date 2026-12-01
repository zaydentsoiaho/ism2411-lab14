import pandas as pd 

#Exercise 1: Inspect the Data

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

#Exercise 1 Observations
#1. The Order ID has 31 missing values so some orders have no identifier
#2. Unit price has dtype str but it should be a float for the calculations.
#3. Quantity sold has 94 missing values which is almsot 2% of the rows.

#Exercise 2: Standard column names
df.columns = df.columns.str.lower().str.replace(" ","_")
print(df.columns.tolist())

#Exercise 3: Handle missing values
print("Before cleaning:", df.shape)

#Fill missing quantities with the mean because only 2% are missing.
#This keeps those orders available for analysis. 
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

#Drop rows missing an order ID or date because these are essential
#for identifiying orders and knowing when they happened.
df = df.dropna(subset=["order_id", "order_date"])

print("After cleaning:", df.shape)
print(df.isnull().sum())

#Exercise 4: Fix types 
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates converted to NaT:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$","", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",","", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

#Exercise 5: Check Duplicates

print("Duplicate rows:", df.duplicated().sum())

#Remove duplicated rows so the same sale is no counted more than once.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

#Exercise 6: Describe 
print(df.describe().to_string())

#The maximum quantity_sold is 9999, while the median is only 3
#The exercise says that 9999 is set as a placeholder and not a real order quantity
#Drop those rows because they will inflate the sales total 
df = df[df["quantity_sold"] !=9999]

#The minimum revneue is -3,268 and that would be flagged as unusual 
#The negative revnues show customer returns, so we keep them to account 
#for the money refunded to customers.

print("Shape after removing placeholder quantities:", df.shape)
