"""Crie uma função que calcule a idade de uma pessoa em dias, 
baseada na data de nascimento e a data do dia atual."""


from datetime import datetime

def calcular_idade_em_dias(data_nascimento, data_atual):
    nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
    atual = datetime.strptime(data_atual, "%d/%m/%Y")
    idade_dias = (atual - nascimento).days
    return idade_dias

data_nascimento = input("Digite a data de nascimento (dd/mm/aaaa): ")
data_atual = input("Digite a data atual (dd/mm/aaaa): ")
idade_em_dias = calcular_idade_em_dias(data_nascimento, data_atual)

print(f"A idade em dias é: {idade_em_dias} dias")
