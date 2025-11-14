senhas_validas = ["1234", "A4B3", "C9D8"]
while True: senha = input("Digite a senha: ") 
if senha in senhas_validas: 
    print("Acesso permitido!") 
    break 
else: 
    print("Acesso negado. Tente novamente.")