import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

class LLMService:
    def __init__(self):
        # We assume GOOGLE_API_KEY is in the environment
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite", # Ou a versão disponível: gemini-1.5-flash caso 3.5 não esteja ativa
            temperature=0.3
        )
        
    def generate_alert_message(self, prompt_text: str) -> str:
        try:
            messages = [
                SystemMessage(content="Você é um assistente de prevenção de riscos de uma seguradora. Sua missão é gerar alertas de texto úteis, amigáveis, diretos e focados na prevenção, para mitigar riscos baseados no evento climático e no tipo de apólice."),
                HumanMessage(content=prompt_text)
            ]
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            print(f"Erro ao gerar mensagem com Gemini: {e}")
            return "ALERTA AUTOMÁTICO: Condições climáticas severas detectadas. Por favor, tome medidas preventivas."
