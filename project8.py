import pandas as pd
import numpy as np 

data = {
    "name": ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Bob", "Grace"],
    "age": [25, None, 35, 28, None, 42, None, 31],
    "salary": [50000, 60000, None, 45000, 70000, None, 60000, 55000],
    "department": ["HR", "Tech", "Tech", None, "HR", "Finance", "Tech", None],
    "promoted": ["yes", "no", "yes", "no", "yes", "no", "no", "yes"]
}

df = pd.DataFrame(data)

def clean_pipeline(df) :

    print(df.isnull().sum())
    median_age = df["age"].median()
    df["age"] = df["age"].fillna(median_age)
    average_salary = df["salary"].mean()
    df["salary"] = df["salary"].fillna(average_salary)
    missing_department = df["department"].mode()[0]
    df["department"] = df["department"].fillna(missing_department)
    df["promoted"] = df["promoted"].map({"yes" : 1 , "no" : 0})
    df["seniority"] = df["age"].apply(lambda x : "Senior" if x>=35 else "Junior")

    print(median_age)
    print(average_salary)
    print(missing_department)
    df.drop_duplicates(inplace=True)
    print(df["promoted"].value_counts())
    print(df["seniority"].value_counts())
    print(df.isnull().sum())
    print(df.shape)
    print(df.dtypes)
    print(df.head())

    print("="*30)
    print("        FINAL SUMMARY ")
    print("="*30)

    print(f"Total employees: {len(df['name'])}")
    print(f"Average salary : {average_salary:.2f}")
    print(f"Promoted : {df['promoted'].sum()}")
    print(F"Not Promoted : {(df['promoted'] == 0).sum()}")
    print(df["seniority"].value_counts())

    print("="*30)

clean_pipeline(df)