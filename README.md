# InsurTech - Plataforma de Alertas Climáticos

Este projeto implementa uma solução baseada em Inteligência Artificial para comunicação proativa com segurados. Utiliza dados meteorológicos reais, um motor de regras focado no tipo de apólice e modelos LLM (Gemini 3.5 Flash Lite) para gerar recomendações práticas que previnam sinistros.

## Arquitetura
A orquestração dos agentes é feita via **LangGraph**:
1. **Weather Collector**: Busca clima na OpenWeatherMap.
2. **Event Identifier**: Sinaliza anomalias climáticas.
3. **Decision Engine**: Cruza eventos com clientes e seguros (Regras de Negócio).
4. **Message Generator**: Chama a API Gemini para gerar mensagens de prevenção.
5. **Notification Simulator**: Simula o disparo de envio.

## Instalação

1. Clone o repositório ou acesse a pasta do projeto.
2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Configuração (Variáveis de Ambiente)
Crie um arquivo `.env` na raiz do projeto contendo as chaves:
```env
GOOGLE_API_KEY=sua_chave_do_google_ai_studio
OPENWEATHER_API_KEY=sua_chave_do_openweathermap # Opcional: Se não colocar, usará mock interno
```

## Como Executar

**Modo CLI (Terminal):**
Executa o fluxo do LangGraph e imprime no console.
```bash
python main.py
```

**Modo Dashboard (Streamlit):**
Sobe o servidor Web com o mapa iterativo via OpenStreetMap e executa o fluxo visualmente.
```bash
streamlit run dashboard/app.py
```
