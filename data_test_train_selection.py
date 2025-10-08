import pandas as pd
from sklearn.model_selection import train_test_split

data=pd.read_csv("dataset_filme.csv")
train_data, test_data=train_test_split(data, train_size=500, test_size=200, random_state=42)

train_data.to_csv("filme_train.csv", index=False)
test_data.to_csv("filme_test.csv", index=False)