# Ejercicio 6: Cálculo del Impuesto
# Enunciado: Escribe un programa que calcule el impuesto sobre los ingresos anuales de una persona. 
# Pide al usuario que introduzca su ingreso anual. Si el ingreso es menor o igual a 10,000, el impuesto es del 10%. 
# Si es menor o igual a 30,000, el impuesto es del 20%. Si es mayor a 30,000, el impuesto es del 30%. Usa condicionales para calcular el impuesto.

ingreso: int = int(input("Introduce tus ingresos anuales: "))
impuesto: float = 0

if ingreso <= 10000:
    impuesto = ingreso * 0.10
elif ingreso > 10000 or ingreso <= 30000:
    impuesto = ingreso * 0.20
else:
    impuesto = ingreso * 0.30
    
print(f"El impuesto es {impuesto}")