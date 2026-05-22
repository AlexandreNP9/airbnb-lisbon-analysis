import pandas as pd

# ---------- FAZER UM SAMPLE DO DATASET ----------

# 1. Ler o dataset completo
df = pd.read_csv("data/listings.csv")

# 2. Criar uma amostra aleatória de 5000 linhas
df_sample = df.sample(n=5000, random_state=42)

# 3. Salvar o sample em um novo arquivo
df_sample.to_csv("data/listings_sample.csv", index=False)

print("Sample criado com sucesso!")