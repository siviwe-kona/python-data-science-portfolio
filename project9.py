import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

#chart type 1 - Overall Survivors vs Non-Survivors.
#Gives you a visual diagram of Passengers who Survived and Did not Survive.

plt.figure(figsize=(8,5))
sns.countplot(data=df , x="Survived" , hue="Survived")
plt.title("Overall count of Survivors vs Non-Survivors")
plt.xlabel("Survivors & Non-Survivors")
plt.ylabel("Count")
plt.legend(labels=["Non-Survivors" , "Survivors"])
plt.savefig("chart1.png")
plt.show()

#chart type 2 - Survival Rate by Sex and Pclass
#Takes the Pclass and gives you the Survival rate by Sex

plt.figure(figsize=(8,5))
sns.barplot(data=df , x="Pclass" , y="Survived" , hue="Sex")
plt.title("Survival Rate by Sex and Pclass")
plt.xlabel("Passenger class")
plt.ylabel("Survival Rate")
plt.savefig("chart2.png")
plt.show()

#chart type 3 - Age distributions of Survivors vs Non-Survivors.
#Splits the ages of survivors and non-survivors.
#Draws the Probability Distribution Curve.
plt.figure(figsize=(8,5))
sns.histplot(data=df , x="Age" , hue="Survived" , bins=30 , kde=True)
plt.title("Age distributions of Survivors vs Non-Survivors")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.legend(labels=["Did not survive" , "Survived"])
plt.savefig("chart3.png")
plt.show()

#chart type 4 - Fare distributions by Class
#Boxplot that gives you Q3 , Q2 and Q1.
#empty rings are outliners
#Also gives you the Max and Min
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="Pclass" , y="Fare")
plt.title("Fare distribution by Class")
plt.xlabel("Passenger Class")
plt.ylabel("Fare")
plt.savefig("chart4.png")
plt.show()

#chart type 5 - Correlation Heatmap of full dataset
#Close to 0 means no correlation between varibles
#close to 1 means strong positive correlation between variables
#close to -1 means negative correlation between variables
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True) , annot=True , cmap="coolwarm" , fmt=".2f")
plt.title("Correlation Heatmap")
plt.savefig("chart5.png")
plt.show()