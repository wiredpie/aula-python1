# Desafio 1 - Monitoramento de equipamentos 

equipamentos = [
    { "nome": "Equipamento 01", "temperatura": 25 },
    { "nome": "Equipamento 02", "temperatura": 32 },
    { "nome": "Equipamento 03", "temperatura": 28 },
    { "nome": "Equipamento 04", "temperatura": 35 }
]


# Extras do desafio: mudando a lista de dicionários:

equipamentos.extend([
    {"nome": "Equipamento 05", "temperatura": 15},
    {"nome": "Equipamento 06", "temperatura": 48}
]) #equipamentos adicionados 

equipamentos[1]["temperatura"] = 30 # temperatura do equipamento 02 alterada



for equipamento in equipamentos:
    nome = equipamento["nome"]
    temperatura = equipamento["temperatura"]
    if temperatura <= 30:
        print(f"{nome} - NORMAL")
    else:
        print(f"{nome} - ALERTA")




# ==============================================================================
# Desafio 2 - Cental de monitoramento 

servidores = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60},
]

servidores.append({"nome": "Servidor 05", "temperatura": 35, "umidade": 80}) # servidor extra do desafio


for servidor in servidores:
    nome = servidor["nome"]
    temperatura = servidor["temperatura"]
    umidade = servidor["umidade"]
    if temperatura >= 30:
        print(f"{nome} - ALERTA")
    elif umidade >= 70:
        print(f"{nome} - ALERTA")
    else:
        print(f"{nome} - NORMAL")

        