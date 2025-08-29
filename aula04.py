
def verificar_palindromos(string):
    pilha = []
    for caracter in string:
        pilha.append(caracter)
    texto_vazio = ""
    while pilha:
        texto_vazio += pilha.pop()
    if texto_vazio == string:
        print("É Palíndromo")
    else:
        print("Não é Palíndromo")

verificar_palindromos("ovo")

def inverter_string(string):
    pilha=[]
    for caracter in string:
        pilha.append(caracter)
    texto_vazio = ""
    while pilha:
        texto_vazio += pilha.pop()
    print(texto_vazio)

inverter_string("jorge")

def decimal_binario(decimal):
    pilha = []
    while decimal != 0:
        binario = decimal % 2
        pilha.append(binario)
        decimal = decimal // 2
    vazio = ""
    while len(pilha) > 0:
        numero = pilha.pop()
        vazio = vazio + str(numero)
    return vazio
print(decimal_binario(10))





