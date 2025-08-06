#600851475143
numToCheck = 600851475143
currentNum = 2
largestPrime = 0

while currentNum <= numToCheck:

    #Checando se numero eh um fator do numero a ser checado
    if (numToCheck % currentNum == 0):
        numToCheck = numToCheck / currentNum #Dividiu o numero
        largestPrime = currentNum #Mais novo primo descoberto
    else:
        currentNum += 1 #Vai andando ate achar o proximo numero divisor

print("El mayor primo: " + str(largestPrime))