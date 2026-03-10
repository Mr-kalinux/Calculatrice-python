#calculatrice python 
print("sélectionner l'option de calcul :\nC : calcul standard\nE : équation\nS : suite\nD : dérivée")
type = input("entrez le type de calcul que vous voulez : ")
if type == "C":
	choix = input("calcul +/-/*///**/R/= : ")
	a = float(input("entrez un nombre : "))	
	b = float(input("entrez un nombre : "))
	if choix == "+":
		result = a + b
		print(result) 
	elif choix == "-":
		result = a - b
		print(result)
	elif choix == "*":
		result = a * b
		print(result)
	elif choix == "/":
		resultvirg = a / b 
		result = a // b
		reste = a % b 
		print(resultvirg, result, reste)
	else :
		result = a ** b 
		print(result)
	while True :
		choix = input("calcul +/-/*///**/R/= : ")
		if choix == "=":
			print(result)
			break
		else : 
			c = float(input("entrez un nombre : "))
			if choix == "+":
				result = result + c
				print(result)
			elif choix == "-":
				result = result - c 
				print(result)
			elif choix == "*":		
				result = result * c 
				print(result)
			elif choix == "/":
				result = result / c 
				print(result)
			elif choix == "**":
				result = result ** c 
				print(result)
elif type == "E" :
	print("choisissez le type :\n1 : premier degrès\n2 : second degrès")
	équation = input("type d'équation :")
	if équation == "1" :
		a = float(input("Entrez la valeur de a : "))
		b = float(input("Entrez la valeur de b : "))
		if a == 0 and b == 0 :
			print("il y a uen infinité de solutions")
		else : 
			x = -b / a 
			print("la solution est : ", x)

else : 
	print("pas encore coder")