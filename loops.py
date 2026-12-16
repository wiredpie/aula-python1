# Atividades feitas em aula 


# Exemplo 1 : lista normal 
compras = ["arroz", "feijão", "farinha", "salada", "ovos"]

for alimento in compras:
    print(f"Hoje eu comi {alimento}.")




# ===================================================================
# Exemplo 2 : lista de dicionários e range 

compras = [
    {"produto": "maçã", "preço": 1.50},
    {"produto": "banana", "preço": 0.50},
    {"produto": "pitaya", "preço": 7.50},
    {"produto": "melão", "preço": 3.50}
]

for item in range(2): # para item no escopo de 2 índices
    fruta = compras[item]["produto"] # fruta é referente aos itens dentro do escopo definido na lista compras. Puxa valor da chave produto
    print(fruta) 



# ===================================================================
# Teste de automação de adição de números à uma lista e impressão de números pares
# Porque eu sofri tentando fazer isso há uns meses e dessa vez eu entendi! 

numeros = [0]

while numeros[-1] < 10:  # -1 pois verifica o número anterior, o último adicionado à lista 
    numeros.append(numeros[-1] + 1)

for numero in numeros:
    if numero % 2 == 0:
        print(numero) 

