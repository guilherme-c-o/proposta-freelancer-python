nome_cliente = "João da Silva"
servico = "consertar a impressora"
valor_hora = 50.0
hora_prevista = 5
percentual_desconto = 0.1

subtotal = valor_hora * hora_prevista
desconto = subtotal * percentual_desconto
total_final = subtotal - desconto
valor_entrada = total_final - (total_final * 0.5)

print('cliente:', nome_cliente)
print('Serviço:', servico)
print('Valor do Serviço:', subtotal)
print('Desconto:', desconto)
print('Valor com Desconto:', total_final)
print('Valor de Entrada:', valor_entrada)