dados_pedido = "COD:01234|PRODUTO:Caneca Personalizada|QUANTIDADE:2|PRECO_UNITARIO:20.50|STATUS:EM PROCESSAMENTO"

# Etapa 1: Extraindo Informações Básicas
# 1.1. Extraia o Código do Pedido
inicio_cod = dados_pedido.find("COD:") + len("COD:")
fim_cod = dados_pedido.find("|", inicio_cod)
codigo = dados_pedido[inicio_cod:fim_cod]
print("Código do pedido:", codigo)

# 1.2. Extraia o Nome do Produto
inicio_produto = dados_pedido.find("PRODUTO:") + len("PRODUTO:")
fim_produto = dados_pedido.find("|QUANTIDADE:")
produto = dados_pedido[inicio_produto:fim_produto]
print("Produto:", produto)

# Etapa 2: Manipulando e Formatando Dados
# 2.1. Calcule o Preço Total
# Extraindo quantidade
inicio_quantidade = dados_pedido.find("QUANTIDADE:") + len("QUANTIDADE:")
fim_quantidade = dados_pedido.find("|", inicio_quantidade)
quantidade_str = dados_pedido[inicio_quantidade:fim_quantidade]
quantidade = int(quantidade_str)

# Extraindo preço unitário
inicio_preco = dados_pedido.find("PRECO_UNITARIO:") + len("PRECO_UNITARIO:")
fim_preco = dados_pedido.find("|", inicio_preco)
preco_unitario_str = dados_pedido[inicio_preco:fim_preco]
preco_unitario = float(preco_unitario_str)

# Calculando preço total
preco_total = quantidade * preco_unitario
print("Preço total:", preco_total)

# 2.2. Padronize o Status
inicio_status = dados_pedido.find("STATUS:") + len("STATUS:")
status = dados_pedido[inicio_status:]
status_minusculo = status.lower()
print("status:", status_minusculo)