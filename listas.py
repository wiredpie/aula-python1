# Atividade de listas.

compras = ["arroz", "feijão", "leite", "café"] #primeiro item = índice 0

# Adicionando itens na lista
compras.append("banana")

# Removendo itens da lista
# compras.pop() <-- boas práticas é usar .pop para remoção apenas do último item da lista
compras.remove("banana") # <-- usar para remoção por str independente do índice do item 

print(compras)