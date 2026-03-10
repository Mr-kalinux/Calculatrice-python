valeur1 = float(input("entrez le nombre que vous voulez calculer: "))
opérateur = input("entrez l'opérateur : ")
valeur2 = float(input("entrez l'autre nombre à calculer : "))
if opérateur == "+" :
	résultat = valeur1 + valeur2 
	print(résultat)
elif opérateur == "-" : 
	résultat = valeur1 - valeur2
	print(résultat)
elif opérateur == "*" :
	résultat = valeur1 * valeur2 
	print(résultat)
else :
	résultat = valeur1 / valeur2 
	print(résultat)