# Atividades feitas em aula 


# Exemplo 1 : lista normal 
#compras = ["arroz", "feijão", "farinha", "salada", "ovos"]

#for alimento in compras:
#    print(f"Hoje eu comi {alimento}.")



# Exemplo 2 : lista de dicionários

compras = [
    {"produto": "maçã", "preço": 1.50},
    {"produto": "banana", "preço": 0.50},
    {"produto": "pitaya", "preço": 7.50},
    {"produto": "melão", "preço": 3.50}
]

for item in range(2):
    fruta = compras[item]["produto"]
    print(fruta)

