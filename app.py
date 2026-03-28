# Program para calculo de consumo de energia eletrica
# Autor: Everton

# Entrada
nome= input("nome do aparelho:")
potencia= float(input("potencia do aparelho (W):"))
uso_diario= float(input("horas de uso aparelho por dia (h):"))
dias= int(input("dias de uso por mes:"))
custo_estimado= float(input("Tarifa de energia eletrica (R$):"))

# Processamento
# Calculo do consumo mensal
consumo_mensal= (potencia * uso_diario * dias) / 1000

# Calculo do custo mensal
custo_mensal= consumo_mensal * custo_estimado

# Saida
print("\n--- Resultado ---")
print(f"\nAparelho: {nome} ")
print(f"Consumo mensal: {consumo_mensal:.2f} kWh")
print(f"Custo mensal: R$ {custo_mensal:.2f}")