# 1- Atividade de controle de temperatura com if / else 


#temperatura = int(input("Qual a temperatura da máquina agora em graus Celsius? "))

#if temperatura >= 85:
#    print("ALERTA: temperatura elevada!")
#elif temperatura > 75:
#    print("Temperatura acima do normal.")
#elif temperatura >= 70:
#    print("Temperatura normal.") 
#elif temperatura <= 60:
#    print("Temperatura abaixo do normal.")
#else:
#    print("Valor fora do escopo de análise de temperatura.")



# =====================================================================================
# 2- Atividade de monitoramento contínuo com while 


#temperatura = int(input("Insira temperatura de início da máquina: ")) 

#while temperatura < 80:
#    print("Monitorando equipamento...")
#    temperatura = temperatura + 5
#if temperatura >= 80:
#    print("ALERTA: temperatura elevada!")



# =====================================================================================
# 3- Atividade de verificação de sensores com for 


#sensores = ["Sensor 01", "Sensor 02", "Sensor 03", "Sensor 04"]
#sensores.extend(["Sensor 05", "Sensor 06", "Sensor 07"])  # sensores extras do "desafio"

#for sensor in sensores:
#    print("Verificando " + sensor) 



# ======================================================================================
# 4- Atividade de identificação de sensores em situação de alerta: for + comparação + if 

sensores = { 
    "Sensor 01": 25,
    "Sensor 02": 31,
    "Sensor 03": 24,
    "Sensor 04": 35
}

sensores["Sensor 05"] = 27
sensores["Sensor 06"] = 40

for sensor, temperatura in sensores.items(): 
    if temperatura <= 30:
        print(f"{sensor} - OK")
    else:
        print(f"{sensor} - ALERTA")

