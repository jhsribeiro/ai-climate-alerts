# Relatório Técnico - Plataforma Proativa de Alertas Climáticos

## 1. Objetivo
O objetivo deste projeto foi desenvolver uma ferramenta inteligente que atua de forma preventiva na gestão de risco para seguradoras. Em vez de operar apenas após a ocorrência do sinistro (reparação), o sistema monitora proativamente eventos meteorológicos através de coordenadas geográficas e aciona segurados localizados em zonas de perigo com recomendações práticas, focando na proteção da vida e mitigação de danos aos bens (veículos, residências, lavouras).

## 2. Arquitetura e Fluxo de Solução
A solução adota uma arquitetura baseada em Grafos de Estado utilizando o framework **LangGraph**. A escolha do LangGraph permite gerenciar o ciclo de vida dos agentes de forma determinística, garantindo que a tomada de decisão obedeça aos critérios regulatórios antes de qualquer envio de mensagem pelo LLM.

**Nodes do Fluxo (Agentes):**
1. **Weather Collector**: Responsável pela captura de dados (via OpenWeatherMap) utilizando Latitude e Longitude.
2. **Event Identifier**: Filtra ruídos climáticos, destacando apenas condições severas (ventos > 60km/h, chuva > 30mm/h, granizo, etc.).
3. **Decision Engine**: O núcleo das regras de negócio. Cruza o evento com o tipo de apólice (ex: Granizo + Automóvel = Acionamento. Granizo + Vida = Não acionamento direto).
4. **Message Generator**: Orquestra o modelo **Gemini 3.5 Flash Lite** para redigir o SMS ou WhatsApp preventivo, injetando o contexto do cliente.
5. **Notification Simulator**: Registra as saídas geradas e simula o envio pelos canais preferenciais do segurado.

## 3. Tecnologias Utilizadas
* **Python**: Linguagem principal do projeto.
* **LangGraph & LangChain**: Orquestração do pipeline de agentes e integração com GenAI.
* **Gemini 3.5 Flash Lite**: Modelo de Linguagem de Grande Escala focado em respostas rápidas e contexto enxuto, provendo ótimo custo-benefício para alto volume de mensagens (mensageria push).
* **OpenWeatherMap API**: Fonte de dados meteorológicos, consultada por Lat/Lon mitigando risco de custos altos em APIs de Maps.
* **Streamlit & Folium (OpenStreetMap)**: Construção de um Dashboard interativo com geolocalização plotada em mapas Open-Source.

## 4. Diferenciais Implementados
* **Dashboard Visual Interativo**: Permite a visualização geográfica exata dos clientes no mapa e a execução da simulação por um clique.
* **Segurança Financeira (Pulo do Gato)**: Eliminação do Google Maps em prol do OpenStreetMap (via `folium`), além do uso do Gemini Flash Lite (mais barato) e do OpenWeatherMap, focando em escalabilidade a baixo custo.
* **Foco Preventivo (Hyper-personalização)**: O Prompt injetado no LLM não informa apenas o clima; ele cruza o tipo de apólice para sugerir, por exemplo, recolher o carro para a garagem durante risco de granizo, ativando a percepção de valor do cliente para com a seguradora.

## 5. Conclusão
O sistema construído estabelece as bases de um serviço InsurTech maduro. O acoplamento fraco entre os *nodes* do LangGraph permite expandir o motor de decisões ou trocar o provedor de clima facilmente. A estratégia reduz os custos de reparação da seguradora, e melhora a experiência e o engajamento do cliente, cumprindo o objetivo acadêmico e profissional estipulado.
