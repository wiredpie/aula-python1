# Casting em inserção de dados e depois em print:

# ==============================================

# Parte 1: str, int e float

idade = int(input("Insira sua idade: "))
altura = float(input("Insira sua altura: "))

print(str(idade) + ":" + str(type(idade)))
print(str(altura) + ":" + str(type(altura)))


# print(altura , ":" , type(altura))  
# ^ Assim também dá certo, mas não é claro para quem está lendo o código que foi feito casting para string. 




# ==============================================

# Parte 2: leitura de booleano com int 

estudando = int(input("Você está estudando Python? Digite 1 para sim, e 0 para não: "))
print(bool(estudando))

