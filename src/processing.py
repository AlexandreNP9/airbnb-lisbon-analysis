import pandas as pd

# ---------- LER O SAMPLE CRIADO ----------
df = pd.read_csv("data/listings_sample.csv")

# Selecionar colunas relevantes para análise
df_selected = df[
    [
        'price',
        'room_type',
        'property_type',
        'neighbourhood_cleansed',
        'number_of_reviews',
        'review_scores_rating',
        'availability_365'
    ]
]

# Visualizar
print(df_selected.head())

# Informações
print(df_selected.info())