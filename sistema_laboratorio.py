##Dados de Saúde
print("Seja Bem vindo(a)!!\nPara iniciarmos o seu atendimento")
nome_paciente = input("Digite seu nome: ")
idade_paciente = int(input("Digite sua idade: "))
exame_solicitado = input("Digite o exame solicitado: ").strip().lower()
# Lista de exames
exames = ["glicemia", "colesterol", "triglicérides", "tgo", "tgp"]
# Valores máximos esperados (o resultado deve ser menor ou igual a estes valores)
limites_maximos_esperados = [99, 190, 150, 40, 41]
print("Qual foi o resultado obtido no seu exame?")
resultado_exame = int(input("Digite o resultado do exame: "))
# Verifica se o exame solicitado está na nossa lista de referência
if exame_solicitado in exames:
    indice = exames.index(exame_solicitado)
    limite = limites_maximos_esperados[indice]
# Compara o resultado do paciente com o limite correspondente
    if resultado_exame <= limite:
        print("Você está dentro do valor de referência!")
    else:
        print("Seu resultado está acima do valor de referência recomendado.\nVamos investigar!")
#Dados para cálculos do IMC
altura_paciente = float(input("Digite sua altura: "))
peso_paciente = int(input("Digite seu peso: "))
imc = peso_paciente / (altura_paciente ** 2)
print("Com base na sua altura e peso, seu imc é de:" , imc)
#Referência de IMC
referencia_imc = [18.5, 25, 30, 35, 40]
if imc < 18.5:
    print("Você está abaixo do peso ideal.")
elif imc >= 18.5 and imc < 25:
    print("Você está no peso ideal.")
elif imc >= 25 and imc < 30:
    print("Você está com sobrepeso.")
elif imc >= 30 and imc < 35:
    print("Você está com obesidade grau I.")
elif imc >= 35 and imc < 40:
    print("Você está com obesidade grau II.")
else:
    print("Você está com obesidade grau III.")

print("Esta é uma condição que precisa de avaliação médica!\nE possivelmente é o que está causando essa alteração nos seus exames.\nNão deixe para amanhã a sua saúde, agende uma avaliação personalizada com um de nossos especialistas!")