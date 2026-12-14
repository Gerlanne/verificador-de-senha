
senha = input("digite a senha ")

tem_letra_maiuscula = False
tem_letra_minuscula = False
tem_caracteres_especiais = False


for senhas in senha:
    if senhas.isupper():
      tem_letra_maiuscula = True
    if senhas.islower():
      tem_letra_minuscula = True
    if senhas.isalnum():
      tem_caracteres_especiais = True
if len(senha) >=8 and tem_letra_maiuscula and tem_letra_minuscula:
  print("senha forte")
else:
  print("senha fraca")