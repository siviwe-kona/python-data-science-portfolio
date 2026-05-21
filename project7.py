import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

survival_age = df.groupby("Survived")["Age"].mean()
children = df[df["Age"] < 18]
children_who_survived = children["Survived"].mean()*100
fare_by_class = df.groupby("Pclass")["Fare"].mean()
male_female_each_class = df.groupby("Pclass")["Sex"].value_counts()

print("="*30)
print("    FINAL SUMMARY")
print("="*30)

print(f"Average age - Survived : {survival_age[1]:.1f} | Did not survive : {survival_age[0]:.1f}")
print(f"Children survival rate : {children_who_survived:.1f}%")
print(f"Highest avearage fare  : Class {fare_by_class.idxmax()} at £{fare_by_class.max():.2f} ")
print("Male vs Female in each class: ")
print(male_female_each_class)

print("="*30)



