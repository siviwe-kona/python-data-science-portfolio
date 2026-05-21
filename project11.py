import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score , confusion_matrix , classification_report
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

def ml_pipeline(df) :
    
    features = ["Pclass" , "Sex" , "Age" , "Fare" , "SibSp" , "Parch" , "FamilySize"]
    target = "Survived"

    df["Sex"] = df["Sex"].map({"male" : 0 , "female" : 1})
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1 
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df = df[ features + [target]].dropna()

    X = df[features]
    Y = df[target]

    print(X.shape)
    print(Y.shape)

    X_train , X_test , Y_train , Y_test = train_test_split(X , Y , random_state=50 , test_size = 0.3)

    print(f"Training Set - {X_train.shape}")
    print(f"Testing Set  - {X_test.shape}")

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    model = LogisticRegression()
    model.fit(X_train , Y_train)

    print("Model trained Successfully!")

    y_pred = model.predict(X_test)

    print(f"Accuracy - {accuracy_score(Y_test , y_pred):.4f}")
    print(f" {confusion_matrix(Y_test , y_pred)}")
    print(f" {classification_report(Y_test , y_pred)}")

    plt.figure(figsize=(6,4))
    sns.heatmap(confusion_matrix(Y_test , y_pred),
                annot = True , fmt ="d" , cmap = "Blues",
                xticklabels=["Did not Survive" , "Survived"] ,
                yticklabels=["Did not Survive" , "Survived"]
    )
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.show()

    print("="*30)
    print("    FINAL SUMMARY")
    print("="*30)

    print(f"Accuracy - {accuracy_score(Y_test , y_pred)*100:.2f}%")
    print(f"Total Tested - {len(Y_test)}")
    print(f"Correct Predictions - {sum(y_pred == Y_test)}")
    print(f"Incorrect Prediction - {len(Y_test) - sum(y_pred == Y_test)}")

    print("="*30)

ml_pipeline(df)

    