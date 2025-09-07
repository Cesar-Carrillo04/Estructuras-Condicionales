med1 = float(input("Ingresa la primer medida del triangulo: "))
med2 = float(input("Ingresa la segunda medida del triangulo: "))
med3 = float(input("Ingresa la tercer medida del triangulo: "))

if med1 == med2 == med3:
    print("El triángulo es equilátero.")
elif med1 == med2 or med2 == med3 or med1 == med3:
    print("El triángulo es isósceles.")
else:
    print("El triángulo es escaleno.")
