from pydantic import BaseModel
from typing import List, Optional

class Policyholder(BaseModel):
    id: str
    nome: str
    email: str
    telefone: str
    cidade: str
    estado: str
    lat: float
    lon: float
    tipo_seguro: str
    canal_preferencial: str

class WeatherEvent(BaseModel):
    cidade: str
    lat: float
    lon: float
    condicao: str
    descricao: str
    severidade: str # Baixa, Media, Alta
    temperatura: float
    chuva_1h: float
    velocidade_vento: float
    
class AlertMessage(BaseModel):
    policyholder_id: str
    mensagem: str
    canal: str
    sucesso: bool = False
