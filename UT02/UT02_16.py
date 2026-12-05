"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15 # porcentaje

horas = int(input("Horas trabajadas: "))

if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra

bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

# Aserciones
assert ordinarias + extra == horas, "Las horas no coinciden"
assert ordinarias <= HORAS_ORDINARIAS, "Demasiadas horas ordinarias"
assert neto <= bruto, "El neto no puede superar al bruto"
assert RETENCION <= 100, "La retención no es válida"
assert retencion >= 0, "La retención no puede ser negativa"

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))
