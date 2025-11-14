with open('notas.txt','r') as f: linhas=f.readlines()
total=0
aprovados=[]
for l in linhas:
    n,nota=l.strip().split(',')
    nota=float(nota)
    print(f"{n}: {nota}")
    total+=nota
    if nota>=7: aprovados.append(n)
print(f"Média: {total/len(linhas):.2f}")
with open('aprovados.txt','w') as f:
    for n in aprovados: f.write(n+'\n')


import json
dados={"empresa":"TechCode","funcionarios":[{"nome":"Alice","idade":28,"cargo":"Dev"},{"nome":"Rafa","idade":35,"cargo":"Gerente"},{"nome":"João","idade":22,"cargo":"Estagiário"}]}
with open('empresa.json','w') as f: json.dump(dados,f)
with open('empresa.json','r') as f: c=json.load(f)
for fun in c['funcionarios']:
    if fun['idade']<30: print(fun['nome'])


numeros=[3,5,7,9,11]
print(list(map(lambda x:x*2,numeros)))


idades=[15,22,18,30,12,25]
print(list(filter(lambda x:x>=18,idades)))


palavras=["python","map","filter","lambda","json","file"]
print([len(p) for p in palavras])
print([p for p in palavras if len(p)>4])
print([p.upper() for p in palavras])
