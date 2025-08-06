#Decidi fazer por brute-force usando alguns dos numeros primos 
#já conhecidos e menores que o numero a checar

numToCheck = 600851475143
currentNum = 2
largestPrime = 0

#Seguindo as regras matematicas, 'n = a * b'  e  'n = sqrt(n) * sqrt(n)'.
#Logo, 'a' e 'b' <= 'sqrt(n)'
#E como o proprio numero a ser checado sera um fator dele mesmo, pode ser desconsiderado
while currentNum * currentNum < numToCheck:

    #Checando se numero primo eh um fator do numero a ser checado
    if (numToCheck % currentNum == 0):
        largestPrime = currentNum #Mais novo primo descoberto
        numToCheck = numToCheck / currentNum #Dividiu o numero
    else:
        currentNum += 1

print("El mayor primo: " + str(largestPrime))