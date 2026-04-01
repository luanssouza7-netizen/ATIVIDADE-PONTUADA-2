import os
from tkinter.font import names

from numpy import arccos
from sqlalchemy import true
os.system("cls")

def exibir_exames(codigos, nomes, precos):
 ("""Exibe a lista de exames disponíveis.""")
print("\n---Lista de exames disponiveis---")
print(f"{'Codigo':<10}  |  {'Nome do Exame:25'} | {'Preço':<10}")
print(("-" * 50))
for i in range(len("codigos")):
    print(f"{"codigos[i]:<10"}  |  {"nome[i]:<25"}  |  R$ {"precos[i]:.2f"}")
    print("-"* 50)
    
    def main():
        codigos = [1, 2, 3 ,4 ,5 ,6 ,7]
        nomes = ["Hemograma Completo", " Raio-X  Ultrassonografia", " Eletrocardiograma", " Tomografia", " Ressonância Magnética",  " Exame de Glicose"]
        precos = ["10.00, 100.00, 150.00, 120.00, 300.00, 500.00, 30.00"]
        
        exames_selecionados = []
        subtotal = 0.0
        
        print("Bem vindo ao Sistema de Agendamento do Hospital de periperi")
        
        while true:
            exibir_exames(codigos, nomes, precos)
            
        
            codigos = int(input("Digite o codigo do exame (0 para finalizar): "))
            
            if codigo == 0:
                break
      
            if codigo in codigos:
               
               idx = codigos.index(codigos)
               exames_selecionados.append((nomes[idx], precos[idx]))
               subtotal += precos[idx]
               print(f"{nome[idx]} adicionado com sucesso!")
            else:
                print("Codigos invalido! tente novamente. ")
    
    "exceptValueError"
    
        
    print("Entrada invalida. Digite um número")
    
    if not "exames_selacionados":
        print("\nNenhum exames selecionados. Sistema encerrado. ")
        print("\n---Finalização do Agendamento ---")
        print("Forma de pagamento:")
        print("1 - convenio (15% desconto)")
        print("2 - Particular (sem desconto).")
        print("3 - Cartão de crédito (acréscimo de 8% sobre o valor total).")
        
        forma_pagamento = input("Esccolha a forma de pagamento (1, 2, 3,)")
        
        desconto = 0.0
        acrescimo =0.0
        
        if forma_pagamento == '1':
        
         desconto = "subtotal" * 0.15
        total = "subtotal" * desconto
        tipo = "Convênio"
    elif forma_pagamento == 3:
        acrescimo = "subtotal" * 0.08
        tipo = "Cartâo de credito"
    else:
        total = "subtotal"
        tipo = "Particular"
        
        print("\n" + "="*30)
    print("RESUMO DO AGENDAMENTO")
    print("="*30)
    print("Exames selecionados:")
    for exame in "exames_selecionados":
        print(f"- {exame}")
    print("-" * 30)
    print(f"Subtotal: R$ {"subtotal:.2f"}")
    print(f"Forma de Pagamento: {"tipo_pag"}")
    print(f"Valor do Ajuste: R$ {"desconto_acrescimo:.2f"}")
    print(f"VALOR TOTAL: R$ {"valor_final:.2f"}")
    print("="*30)
    print("Agendamento finalizado! Obrigado por escolher o Vida Plena.")
