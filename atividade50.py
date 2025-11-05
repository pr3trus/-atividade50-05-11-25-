# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
nome = str(input("Digite seu nome: "))
notas = [float(input("Digite sua 1° nota: ")), float(input("Digite sua 2° nota: ")), float(input("Digite sua 3° nota: "))]
media = sum(notas) / 3 
if media >= 7.0:
    print(f"Nome: {nome} | Média: {media:.2f} | Situação: Aprovado!")
elif media >= 5.0 and media <= 6.9:
     print(f"Nome: {nome} | Média: {media:.2f} | Situação: Recuperação.")
else:
      print(f"Nome: {nome} | Média: {media:.2f} | Situação: Reprovado!")