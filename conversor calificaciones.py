print("Conversor de calificaciones numéricas a letras")
calificacion = int(input("Introduce una calificación (0-100): "))

if 90 <= calificacion <= 100:
    print("Calificación: A")
elif 80 <= calificacion <= 89:
    print("Calificación: B")
elif 70 <= calificacion <= 79:
    print("Calificación: C")
elif 60 <= calificacion <= 69:
    print("Calificación: D")
elif 0 <= calificacion < 60:
    print("Calificación: F")
else:
    print("Calificación fuera de rango.")
