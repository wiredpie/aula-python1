# Atividade de dicionários. Armazenando dados em chaves e valores correspondentes.

pessoa =  {
    "nome": "Ana",
    "idade": 28, 
    "cidade": "Salvador",
    "profissao": "Desenvolvedora"
    }


# Mudando valores dentro de chaves 
pessoa["cidade"] = "São Paulo"
pessoa["profissao"] = "Operadora de Data Center"


# Exibindo saída com das chaves desejadas 
print(pessoa["nome"] + " " + pessoa["profissao"])

