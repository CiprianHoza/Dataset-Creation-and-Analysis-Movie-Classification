import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)

train_data=pd.read_csv("filme_train.csv")
test_data=pd.read_csv("filme_test.csv")

def analiza_valori_lipsa(data, titlu):
    print(f"\n Analiza valori lipsa - {titlu}")
    missing=data.isnull().sum()
    procent=100*missing/len(data)
    analiza=pd.DataFrame({'Valori lipsa': missing, 'Procent': procent})
    print(analiza[analiza['Valori lipsa']>0])

def statistici_descriptive(data, titlu):
    print(f"\n Statistici descriptive - {titlu}")
    print(data.describe(include=[np.number]))
    print(data.describe(include=['object']))

def distributii_numerice(data, titlu):
    numeric_cols=data.select_dtypes(include=[np.number]).columns.tolist()
    for col in numeric_cols:
        plt.figure()
        sns.histplot(data[col], kde=True)
        plt.title(f"Distributia: {col} ({titlu})")
        plt.show()

def distributii_categorice(data, titlu):
    cat_cols=data.select_dtypes(include=['object']).columns.tolist()
    for col in cat_cols:
        plt.figure()
        sns.countplot(data=data, x=col, order=data[col].value_counts().index)
        plt.title(f"Frecvente: {col} ({titlu})")
        plt.xticks(rotation=45)
        plt.show()

def analiza_corelatii(data, titlu):
    plt.figure(figsize=(10, 8))
    corelatii=data.select_dtypes(include=[np.number]).corr()
    sns.heatmap(corelatii, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title(f"Heatmap corelatii numerice ({titlu})")
    plt.show()

def relatie_cu_target(data, titlu):
    numeric_cols=data.select_dtypes(include=[np.number]).columns.tolist()
    numeric_cols.remove("Film_bun?")
    for col in numeric_cols:
        plt.figure()
        sns.violinplot(x="Film_bun?", y=col, data=data)
        plt.title(f"Violin plot: {col} vs Film_bun? ({titlu})")
        plt.show()

for data, titlu in [(train_data, "Train"), (test_data, "Test")]:
    analiza_valori_lipsa(data, titlu)
    statistici_descriptive(data, titlu)
    distributii_numerice(data, titlu)
    distributii_categorice(data, titlu)
    analiza_corelatii(data, titlu)
    relatie_cu_target(data, titlu)