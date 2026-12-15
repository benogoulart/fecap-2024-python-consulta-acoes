def dnv():
  x = input("Insira o código de uma ação da bolsa de valores: ")
  with open("ListaBolsa.txt", "r") as arquivo:
      lista = arquivo.readlines()

  for linha in lista:
      if "PETR4" in linha and x == "PETR4":
          print(linha)
      elif "BBDC4" in linha and x == "BBDC4":
          print(linha)
      elif "MGLU3" in linha and x == "MGLU3":
          print(linha)
      elif "ITUB4" in linha and x == "ITUB4":
          print(linha)
      elif "BIDI11" in linha and x == "BIDI11":
          print(linha)
      elif "ABEV3" in linha and x == "ABEV3":
          print(linha)
      elif "BBAS3" in linha and x == "BBAS3":
          print(linha)
      elif "PETR3" in linha and x == "PETR3":
          print(linha)
      elif "PRIO3" in linha and x == "PRIO3":
          print(linha)
      elif "USIM5" in linha and x == "USIM5":
          print(linha)

def again():
  fazer_dnv = input('''
  Você deseja inserir outro código?
  Digite S para SIM ou N para NÃO.
  ''')

  if fazer_dnv.upper() == 'S':
      dnv()
  elif fazer_dnv.upper() == 'N':
      print('Até logo!')
  else:
      again()

dnv()
again()