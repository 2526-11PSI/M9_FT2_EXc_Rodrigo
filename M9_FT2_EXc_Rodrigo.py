#c) Utilizando a estrutura Match, devolver um número de 1 a 5 em numeração
#romana.

romana =int(input("indica um numero de 1 a 5 para te devolver o numero em numeração romana"))
match romana:
  case 1:
    print("I")
  case 2:
    print("II")
  case 3:
    print("III")
  case 4:
    print("IV")
  case 5:
    print("V")

