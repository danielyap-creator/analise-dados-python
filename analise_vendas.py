import pandas as pd 

dados = {
    "produto": ["Notebook", "Mouse", "Teclado", "Monitor"],
    "preco": [2500, 150, 300, 1200],
}

df = pd.DataFrame(dados)

print("Tabela de produtos:")
print(df)

print("\nPreço médio dos produtos:")
print(df["preco"].mean())