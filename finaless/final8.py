meses = ("enero", "febrero", "marzo", "abril",  "Mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")

num_mes = int(Input("Ingrese un número del 1 al 12: "))

if 1 <= num_mes <= 12:
    print(f"El mes correspondiente es {meses[num_mes - 1]}")
else:
    print("Numero inválido.")