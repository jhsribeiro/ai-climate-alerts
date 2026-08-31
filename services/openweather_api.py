import os
import requests
from typing import Optional
from models.schemas import WeatherEvent

class OpenWeatherAPI:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENWEATHER_API_KEY", "dummy_key")
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather_by_coords(self, lat: float, lon: float, city_name: str) -> Optional[WeatherEvent]:
        # For simulation without a real API key, we can mock the response 
        # based on the city if the key is 'dummy_key'
        if self.api_key == "dummy_key":
            return self._mock_weather(lat, lon, city_name)

        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": "metric",
            "lang": "pt_br"
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            condicao = data["weather"][0]["main"]
            descricao = data["weather"][0]["description"]
            temp = data["main"]["temp"]
            vento = data["wind"].get("speed", 0) * 3.6 # m/s to km/h
            chuva = data.get("rain", {}).get("1h", 0.0)
            
            severidade = self._calculate_severity(condicao, chuva, vento, temp)
            
            return WeatherEvent(
                cidade=city_name,
                lat=lat,
                lon=lon,
                condicao=condicao,
                descricao=descricao,
                severidade=severidade,
                temperatura=temp,
                chuva_1h=chuva,
                velocidade_vento=vento
            )
        except Exception as e:
            print(f"Erro ao buscar clima para {lat},{lon}: {e}")
            return None
            
    def _calculate_severity(self, condicao: str, chuva: float, vento: float, temp: float) -> str:
        if chuva > 30 or vento > 60 or "extreme" in condicao.lower() or "hail" in condicao.lower():
            return "Alta"
        elif chuva > 10 or vento > 40:
            return "Media"
        return "Baixa"
        
    def _mock_weather(self, lat: float, lon: float, city_name: str) -> WeatherEvent:
        # Mock responses for demonstration purposes
        if city_name == "São Paulo":
            # Tempestade com granizo
            return WeatherEvent(cidade=city_name, lat=lat, lon=lon, condicao="Thunderstorm", descricao="tempestade com granizo", severidade="Alta", temperatura=22.0, chuva_1h=45.0, velocidade_vento=70.0)
        elif city_name == "Campinas":
            # Chuva intensa
            return WeatherEvent(cidade=city_name, lat=lat, lon=lon, condicao="Rain", descricao="chuva forte", severidade="Alta", temperatura=24.0, chuva_1h=35.0, velocidade_vento=20.0)
        elif city_name == "Ribeirão Preto":
            # Calor extremo
            return WeatherEvent(cidade=city_name, lat=lat, lon=lon, condicao="Clear", descricao="céu limpo e calor extremo", severidade="Alta", temperatura=41.0, chuva_1h=0.0, velocidade_vento=10.0)
        elif city_name == "Santos":
            # Ventos fortes / ciclone
            return WeatherEvent(cidade=city_name, lat=lat, lon=lon, condicao="Wind", descricao="ventos muito fortes", severidade="Alta", temperatura=26.0, chuva_1h=5.0, velocidade_vento=85.0)
        else:
            # Clima normal
            return WeatherEvent(cidade=city_name, lat=lat, lon=lon, condicao="Clouds", descricao="nublado", severidade="Baixa", temperatura=25.0, chuva_1h=0.0, velocidade_vento=15.0)
