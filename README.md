# airbnb-lisbon-analysis
Análise exploratória e estatística de anúncios do Airbnb na cidade de Lisboa.

# Objetivo
Analisar os anúncios do Airbnb em Lisboa para descobrir:
- padrões de preços,
- tendências de disponibilidade, e 
- comportamento dos anfitriões.

# Dataset
Fonte: https://insideairbnb.com  
Arquivo: listings.csv  
Cidade: Lisboa

# Tecnologias
Python, Pandas, NumPy, Matplotlib, Seaborn, e Jupyter Notebook.

# Principais análises
- Distribuição de preço
- Comparação entre bairros
- Impacto do tipo de acomodação (casa inteira, quarto privado, etc.)
- Padrões de avaliações (reviews)

# Resultados

# Execução
## Como rodar
### Ativar ambiente virtual do Python3
```
python3 -m venv venv
source venv/bin/activate
deactivate
```

### Instalar dependências
```
pip3 install pandas numpy scipy matplotlib seaborn jupyter
```

### Executar o Jupyter Notebook
```
jupyter notebook
```

## Preparar os dados
### Sample
Foi utilizada uma amostra aleatória de 5000 registros para acelerar a análise. os resultados finais foram validados utilizando o dataset completo.

Arquivo /src/sample.py gerou o sample /data/listings-sample.csv