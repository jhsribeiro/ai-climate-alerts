from typing import TypedDict, List, Dict, Any
from models.schemas import Policyholder, WeatherEvent, AlertMessage

class AppState(TypedDict):
    policyholders: List[Policyholder]
    weather_events: Dict[str, WeatherEvent] # Map city -> WeatherEvent
    alerts_to_generate: List[Dict[str, Any]] # Info needed to generate alert
    generated_alerts: List[AlertMessage]
