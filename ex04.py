# Desafio aula 2 - período da manhã
# Pequeno programa de cadastro e casting de dados para exibição

# ============================================================


#    Armazenamento de dados com casting:
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
cidade = input("Digite o nome da cidade onde mora: ")
trabalhando = bool(int(input("Você está trabalhando? Digite 1 para sim, e 0 para não: ")))


#    Exibição de dados com casting e type:
print(f"""
Nome: {nome}  {type(nome)}
Idade: {idade}  {type(idade)}
Altura: {altura}  {type(altura)}
Cidade: {cidade}  {type(cidade)}
Trabalhando: {trabalhando}  {type(trabalhando)}
""")

