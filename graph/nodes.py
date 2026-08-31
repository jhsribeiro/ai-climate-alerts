import json
import os
from typing import Dict, Any

from graph.state import AppState
from services.openweather_api import OpenWeatherAPI
from services.llm_service import LLMService
from prompts.alert_prompts import get_alert_prompt
from models.schemas import Policyholder, AlertMessage

def load_policyholders(state: AppState) -> AppState:
    print("[Node] Loading Policyholders...")
    filepath = os.path.join(os.path.dirname(__file__), "..", "data", "policyholders_mock.json")
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    policyholders = [Policyholder(**item) for item in data]
    return {"policyholders": policyholders}

def collect_weather(state: AppState) -> AppState:
    print("[Node] Collecting Weather Data...")
    api = OpenWeatherAPI()
    events = {}
    
    for ph in state.get("policyholders", []):
        if ph.cidade not in events:
            weather = api.get_weather_by_coords(ph.lat, ph.lon, ph.cidade)
            if weather:
                events[ph.cidade] = weather
                
    return {"weather_events": events}

def decision_engine(state: AppState) -> AppState:
    print("[Node] Decision Engine (Business Rules)...")
    alerts_to_generate = []
    
    for ph in state.get("policyholders", []):
        weather = state.get("weather_events", {}).get(ph.cidade)
        if not weather:
            continue
            
        is_at_risk = False
        # Business Rules
        if weather.severidade == "Alta":
            if "Thunderstorm" in weather.condicao or "Hail" in weather.condicao or "granizo" in weather.descricao.lower():
                if ph.tipo_seguro in ["Automóvel", "Agrícola"]:
                    is_at_risk = True
            elif weather.chuva_1h > 30 or "Rain" in weather.condicao:
                if ph.tipo_seguro in ["Residencial", "Empresarial"]:
                    is_at_risk = True
            elif weather.velocidade_vento > 60:
                if ph.tipo_seguro in ["Residencial", "Empresarial"]:
                    is_at_risk = True
            elif weather.temperatura > 40 or weather.temperatura < 0:
                if ph.tipo_seguro == "Agrícola":
                    is_at_risk = True
        
        if is_at_risk:
            alerts_to_generate.append({
                "policyholder": ph,
                "weather": weather
            })
            
    return {"alerts_to_generate": alerts_to_generate}

def generate_messages(state: AppState) -> AppState:
    print("[Node] Generating LLM Messages...")
    llm = LLMService()
    generated_alerts = []
    
    for item in state.get("alerts_to_generate", []):
        ph = item["policyholder"]
        weather = item["weather"]
        
        prompt = get_alert_prompt(ph.nome, ph.tipo_seguro, weather.condicao, weather.descricao)
        msg_text = llm.generate_alert_message(prompt)
        
        generated_alerts.append(AlertMessage(
            policyholder_id=ph.id,
            mensagem=msg_text,
            canal=ph.canal_preferencial,
            sucesso=False
        ))
        
    return {"generated_alerts": generated_alerts}

def simulate_notifications(state: AppState) -> AppState:
    print("[Node] Simulating Notifications...")
    for alert in state.get("generated_alerts", []):
        print(f"\n>>> Enviando [{alert.canal.upper()}] para ID {alert.policyholder_id}")
        print(f"Mensagem: {alert.mensagem}")
        alert.sucesso = True
        
    return {"generated_alerts": state.get("generated_alerts", [])}
