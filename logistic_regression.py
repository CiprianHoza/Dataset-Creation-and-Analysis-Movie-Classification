import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, confusion_matrix, ConfusionMatrixDisplay
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

train_data=pd.read_csv("filme_train.csv")
test_data=pd.read_csv("filme_test.csv")

train_data = train_data.dropna(subset=['Limba'])
test_data = test_data.dropna(subset=['Limba'])

numeric_features=["Durata_film", "Rating_Imdb", "Metascore", "Numar_premii",
                  "Are_oscar"]
categoric_features=["Gen", "Limba", "Tara"]
target="Film_bun?"

x_train=train_data[numeric_features+categoric_features]
x_test=test_data[numeric_features+categoric_features]

y_train=train_data[target]
y_test=test_data[target]

preprocesare=ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categoric_features)
    ],
    remainder='passthrough'
)

model=Pipeline(steps=[
    ("preprocessor", preprocesare), ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(x_train, y_train)
y_prez=model.predict(x_test)
acuratete=accuracy_score(y_test, y_prez)
precizie=precision_score(y_test, y_prez)

print(f"Acuratete: {acuratete:.3f}")
print(f"Precizie: {precizie:.3f}")

mat_confuzie=confusion_matrix(y_test, y_prez)
print("Matricea de confuzie:")
print(mat_confuzie)
disp=ConfusionMatrixDisplay(confusion_matrix=mat_confuzie)
disp.plot()
plt.show()