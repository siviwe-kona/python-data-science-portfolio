import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

def statistical_report(df):

    age = df["Age"].dropna()
    fare = df["Fare"].dropna()
    sibsp = df["SibSp"].dropna()

    print("---AGE STATISTIC--")
    #start with Ages for descriptive stats
    print(f"Mean        - {age.mean():.4f}") 
    print(f"Median      - {age.median():.4f}")
    print(f"Std Dev     - {age.std():.4f}")
    print(f"Variance    - {age.var():.4f}")
    print(f"Skewness    - {age.skew():.4f}")
    print(f"Kurtois     - {age.kurt():.4f}")

    #then Fare for descriptive stats
    print("---FARE STATISTIC--")
    print(f"Mean     - {fare.mean():.4f}") 
    print(f"Median   - {fare.median():.4f}")
    print(f"Std Dev  - {fare.std():.4f}")
    print(f"Variance - {fare.var():.4f}")
    print(f"Skewness - {fare.skew():.4f}")
    print(f"Kurtois  - {fare.kurt():.4f}")

    #finally for SibSp
    print("---SibSp STATISTIC--")
    print(f"Mean      - {sibsp.mean():.4f}") 
    print(f"Median    - {sibsp.median():.4f}")
    print(f"Std Dev   - {sibsp.std():.4f}")
    print(f"Variance  - {sibsp.var():.4f}")
    print(f"Skewness  - {sibsp.skew():.4f}")
    print(f"Kurtois   - {sibsp.kurt():.4f}")

    #Test if there is a significant difference in Fare paid between survivors and non-survivors using a t-test
    fare_survivors = df[df["Survived"] == 1]["Fare"].dropna()
    fare_non_survivors = df[df["Survived"] == 0]["Fare"].dropna()
    tstat , t_pvalue = stats.ttest_ind( fare_survivors , fare_non_survivors)
    #Calculate Pearson correlation between ages and fare
    fare_age = df[["Age" , "Fare"]].dropna()
    correlation , p_value = stats.pearsonr( fare_age["Age"] , fare_age["Fare"])

    #Plot the Normal Distribution Curve for Fare
    mu = fare.mean()
    std = fare.std()

    x = np.linspace(mu - 4*std , mu + 4*std , 100)
    normal_curve = stats.norm.pdf( x ,mu , std)

    plt.figure(figsize=(8,5))
    plt.plot(x , normal_curve)
    plt.title(f"Normal Distribution - Mean : {mu:.2f} and Std Dev : {std:.2f}")
    plt.xlabel("Fare")
    plt.ylabel("Normal Distribution")
    plt.show()

    #Calculate the 95% Confidence Interval for Fare
    
    confidence = 0.95
    interval = stats.norm.interval( confidence ,
                                   loc = fare.mean() ,
                                   scale = stats.sem(fare)
                 )
    
    print("="*30)
    print("       STATISTICAL SUMMARY")
    print("="*30)

    print(f"T-stat              : {tstat:.4f}") # T-Stat for Fare paid between survivors and non-survivors.
    print(f"P-Value from T-stat : {t_pvalue:.4f}") # P-Value for the T-Stat 
    print(f"Correlation         : {correlation:.4f}") # Correlation between ages and fare
    print(f"P-Value             : {p_value:.4f}") # P-Value for the correlation between ages and fare
    print(f"95% Confidence      : {interval[0]:.2f} to {interval[1]:.2f}") # 95% Confidence Interval for Fare

    print("="*30)

statistical_report(df)