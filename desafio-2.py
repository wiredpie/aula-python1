#Desafio de mini entrevista

#Introdução da entrevista:
print("Seja bem-vindo(a)! Vamos fazer uma rápida entrevista.")


#Perguntas da entrevista:
nome = input("Qual é seu nome? ")
sobrenome = input("Qual seu sobrenome? ")
idade = input("Qual sua idade? ")
area = input("Qual sua área de interesse? ")
disponibilidade = input("Está disponível na parte da manhã, tarde ou noite? ")
pretensao = input("Para finalizarmos, qual sua pretensão salarial? R$")


#Saída com respostas:
print(f"""
===============================
Resumo da entrevista com {nome} {sobrenome}
===============================

Idade: {idade}
Área de interesse: {area}
Disponibilidade: {disponibilidade}
Pretensão salarial: R${pretensao}

-------------------------------

Obrigado, {nome}! Em breve entraremos em contato.
""")