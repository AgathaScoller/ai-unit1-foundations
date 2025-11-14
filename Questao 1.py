notas = [] for i in range(5): 
    nota = float(input(f"Digite a {i+1}ª nota (0 a 10): ")) 
notas.append(nota)
media = sum(notas) / len(notas) 
print(f"Notas digitadas: {notas}") 
print(f"Média final: {media:.2f}")