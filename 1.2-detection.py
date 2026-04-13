# 1.2 Detecção de Anomalia

def detect_anomaly(x):
    anomalies = []
    # Verifica os tempos na lista parâmetro, começando do terceiro tempo para garantir os dois anteriores
    for i in range(2, len(x)):
        # Se o último tempo e os dois que veem antes dele forem maiores que 2000ms, é considerado uma anomalia
        if x[i] > 2000 and x[i-1] > 2000 and x[i-2] > 2000:
            #Joga as anomalias na lista de anomalias
            anomalies.append(i)
    return anomalies

times = [300, 2100, 2300, 2500, 400, 2100, 2800, 2200]
result = detect_anomaly(times)
print(result)  # Saída esperada: [3, 7]