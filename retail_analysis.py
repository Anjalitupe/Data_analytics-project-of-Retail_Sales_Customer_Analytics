
import pandas as pd

# Load the retail dataset
df = pd.read_csv("dataset/customer_shopping_behavior.csv")
# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

#check summary statistics
print(df.describe(include='all'))

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values in 'Review Rating' column with the mean of each category
df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x:x.fillna(x.mean()))
print("\nMissing Values after Imputation:")
print(df.isnull().sum())

#set column names to lower case and replace spaces with underscores
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount_usd'})

print("\nColumn Names after Transformation:")
print(df.columns)

#create a new column age_group based on age
labels=['Young Adult','Adult','Middle Aged','Senior']
df['age_group']=pd.qcut(df['age'], q=4, labels=labels)
print(df[['age','age_group']].head(10))

#create a new column purchase_frequency_days based on purchase_date

frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

print(df[['purchase_frequency_days', 'frequency_of_purchases']].head(10))

#discount_applied and promo_code_used should be the same, check if they are equal
print(df[['discount_applied', 'promo_code_used']].head(10))
print((df['discount_applied']==df['promo_code_used']).all())

#drop promo_code_used column since it is redundant
df=df.drop('promo_code_used', axis=1)
print("\nColumns after dropping 'promo_code_used':")
print(df.columns)

#database connection and loading data into MySQL


from sqlalchemy import create_engine, URL
from getpass import getpass

username = "root"

# Enter password securely when the program runs
password = getpass("Enter MySQL password: ")

connection_url = URL.create(
    "mysql+mysqlconnector",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="retail_analytics"
)

engine = create_engine(connection_url)

# Test MySQL connection
with engine.connect() as connection:
    print("MySQL connection successful!")

# Transfer data
df.to_sql(
    "customer",
    engine,
    if_exists="replace",
    index=False
)

print("Data successfully loaded into MySQL!")

engine.dispose()
