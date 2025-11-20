"""Crie um programa que serve para calcular o preço final de um produto após
aplicar um desconto percentual.
Cálculo de desconto: Calcula o valor do desconto baseado em uma
porcentagem.
Preço final: Determina o novo preço após o desconto.
Formatação: Arredonda o resultado para 2 casas decimais (centavos).
Interação com usuário: Pede os valores necessários e mostra o resultado
formatado."""


def calcular_desconto(preco_original, porcentagem_desconto):
    valor_desconto = (porcentagem_desconto / 100) * preco_original
    preco_final = preco_original - valor_desconto
    return round(preco_final, 2)

preco_original = float(input("Digite o preço original do produto: R$ "))
porcentagem_desconto = float(input("Digite a porcentagem de desconto (ex: 20 para 20%): "))
preco_com_desconto = calcular_desconto(preco_original, porcentagem_desconto)

print(f"O preço final após o desconto é: R$ {preco_com_desconto:.2f}")
