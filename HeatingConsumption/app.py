import requests
import pandas as pd

# API calling
request_url = "https://api.open-meteo.com/v1/forecast?latitude=40.4165&longitude=-3.7026&daily=temperature_2m_max,temperature_2m_min&timezone=Europe%2FBerlin";
data = requests.get(request_url).json()

# Separate values
days = data['daily']['time'][:7]
avg_temp = [0]*7
consumption = [0]*7

for i in range(7):
    avg_temp[i] = round((data['daily']['temperature_2m_max'][i] + data['daily']['temperature_2m_min'][i]) / 2, 2)
    if avg_temp[i] <= 15:
        consumption[i] = 15 - avg_temp[i]

# Export to excel
df = pd.DataFrame({
    'Día': days,
    'Tª media (ºC)': avg_temp,
    'Consumo de calefacción': consumption
})
df.to_excel("consumo_de_calefaccion.xlsx", index=False)