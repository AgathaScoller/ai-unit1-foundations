# FOR
# 1 - Tabuada
x = int(input("Número: "))
for i in range(1, 11): print(f"{x} * {i} = {x*i}")

# 2 - Soma N
N = int(input("N: "))
soma = 0
for i in range(1, N+1): soma += i
print("Soma:", soma)

# 3 - Contar vogais
frase = input("Frase: ").lower()
cont = 0
for l in frase:
    if l in "aeiou": cont += 1
print("Vogais:", cont)

# WHILE
# 1 - Senha
while True:
    if input("Senha: ") == "1234": print("Acesso!"); break
    else: print("Errada!")

# 2 - Menu
while True:
    op = int(input("\n1-Somar 2-Subtrair 0-Sair: "))
    if op == 1: a,b = map(float,input("Dois números: ").split()); print("Soma:", a+b)
    elif op == 2: a,b = map(float,input("Dois números: ").split()); print("Subtração:", a-b)
    elif op == 0: break
    else: print("Inválido")

# LISTAS
# 1 - Média
qtd = int(input("Qtd notas: "))
notas = [float(input("Nota: ")) for _ in range(qtd)]
print("Média:", sum(notas)/qtd)

# 2 - Maior e menor
nums = [float(input("Número: ")) for _ in range(5)]
print("Maior:", max(nums), "Menor:", min(nums))

# 3 - Lista invertida
palavras = ["python","java","c","js","go"]
print("Invertida:", list(reversed(palavras)))

# INTERPRETAÇÃO
soma=0
for i in range(1,6): soma+=i
print("Resultado 1:", soma) # 15

numeros=[2,4,6,8,10]
print("Resultado 2:", numeros[0]+numeros[3]*numeros[-1]) # 82
