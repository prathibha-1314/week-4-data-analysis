"""Week 4 capstone: EDA and sales regression."""
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"outputs"; OUT.mkdir(exist_ok=True)
def main():
    df=pd.read_csv(ROOT/"data"/"sales_data_cleaned.csv",parse_dates=["Date"])
    features=["Segment","Country","Product","Discount Band","Units Sold","Manufacturing Price","Sale Price","Month Number","Year"]
    X=df[features]; y=df["Sales"]
    cats=X.select_dtypes(include="object").columns.tolist()
    nums=[c for c in features if c not in cats]
    prep=ColumnTransformer([("cat",OneHotEncoder(handle_unknown="ignore"),cats),("num",SimpleImputer(strategy="median"),nums)])
    model=Pipeline([("prep",prep),("rf",RandomForestRegressor(n_estimators=400,random_state=42,min_samples_leaf=2))])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    model.fit(Xtr,ytr); pred=model.predict(Xte)
    print("MAE",mean_absolute_error(yte,pred))
    print("RMSE",mean_squared_error(yte,pred)**.5)
    print("R2",r2_score(yte,pred))
    pd.DataFrame({"Actual":yte,"Predicted":pred}).to_csv(OUT/"regression_predictions.csv",index=False)
    country=df.groupby("Country")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8,5)); plt.bar(country.index,country.values)
    plt.title("Sales by Country"); plt.ylabel("Sales"); plt.xticks(rotation=25)
    plt.tight_layout(); plt.savefig(OUT/"sales_by_country.png"); plt.close()
if __name__=="__main__": main()
