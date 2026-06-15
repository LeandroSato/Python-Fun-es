#Coding e Lógica

from funcoes import saudacao, soma, verificar_maioridade

minha_idade = int(input("Digite sua idade: "))

if verificar_maioridade(minha_idade):
    print("Você é maior de idade")

else:
    print("Você é menor de idade")