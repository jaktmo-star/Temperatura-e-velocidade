
import requests

url = f'https://api.open-meteo.com/v1/forecast?latitude={-23.535}&longitude={-47.2619}&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m' 

resposta = requests.get(url)
dados = resposta.json()

clima = dados['current']

print('Cidade Aluminio')
print(f"Temperatura: {clima['temperature_2m']}°C")
print(f"Velocidade do vento: {clima['wind_speed_10m']} km/h")