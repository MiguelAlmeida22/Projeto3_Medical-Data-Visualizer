import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("medical_examination.csv")

# Adiciona a coluna "overweight" e define 1 caso IMC for maior que 25, se não 0
for i in range(len(df)):
    height_m = df.loc[i, "height"] / 100
    bmi = df.loc[i, "weight"] / (height_m * height_m)
    if bmi > 25:
        df.loc[i, "overweight"] = 1
    else:
        df.loc[i, "overweight"] = 0

# Normaliza a coluna "cholesterol", definindo como 0 se o valor for 1 (que é considerado normal) e 1 se o valor for maior que 1 (que é considerado anormal)
for i in range(len(df)):
    if df.loc[i, "cholesterol"] == 1:
        df.loc[i, "cholesterol"] = 0
    elif df.loc[i, "cholesterol"] > 1:
        df.loc[i, "cholesterol"] = 1

# Normaliza a coluna "gluc", definindo como 0 se o valor for 1 (que é considerado normal) e 1 se o valor for maior que 1 (que é considerado anormal)
for i in range(len(df)):
    if df.loc[i, "gluc"] == 1:
        df.loc[i, "gluc"] = 0
    elif df.loc[i, "gluc"] > 1:
        df.loc[i, "gluc"] = 1


def draw_cat_plot():

    # Muda o formato do database para o formato longo, ou seja, deixa as colunas na horizontal ao invés de vertical
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # Junta os dados e resume o total de casos para cada categoria
    df_cat = df_cat.groupby(["cardio", "variable", "value"]).size().reset_index()
    df_cat = df_cat.rename(columns={0: "total"})

    # Gera o fráfico de barras com a coluna "cardio" dividindo 
    fig = sns.catplot(
        data=df_cat,
        x="variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar",
    ).fig

    # Salva o gráfico 
    fig.savefig("catplot.png")
    return fig

def draw_heat_map():
    
    df_heat = df.copy()
    
    # Remove os outliers e dados insconsistentes
    df_heat = df_heat[
        (df_heat["ap_lo"] <= df_heat["ap_hi"]) &
        (df_heat["height"] >= df_heat["height"].quantile(0.025)) &
        (df_heat["height"] <= df_heat["height"].quantile(0.975)) &
        (df_heat["weight"] >= df_heat["weight"].quantile(0.025)) &
        (df_heat["weight"] <= df_heat["weight"].quantile(0.975))
    ]

    # Calcula a correlação entre as variáveis numéricas
    corr = df_heat.corr(numeric_only=True)

    # Cria uma máscara para deixar o mapa mais limpo ocultando a parte superior
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Configura o tamanho da figura
    fig, ax = plt.subplots(figsize=(12, 12))

    # Gera o mapa de calor com a matriz de correlação
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5},
    )

    # Salva o mapa de calor
    fig.savefig("heatmap.png")
    return fig