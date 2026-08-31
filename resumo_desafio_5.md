# Resumo das Discussões - Desafio 5: Sistema de Alertas Meteorológicos

## 🎯 Objetivo Principal
Desenvolver um sistema capaz de monitorar condições meteorológicas via API e gerar comunicações automáticas e direcionadas para clientes de uma seguradora, baseado na região e no tipo de produto segurado (vida, automóvel, residencial, carga, etc.).

## 💡 O Diferencial do Negócio ("Pulo do Gato")
O foco não é ser apenas um aplicativo de clima (como ressaltou o Rodrigo S.), mas sim um serviço **preventivo** de gestão de risco. A seguradora deve agregar valor informando ações práticas que o segurado deve tomar para proteger a si e aos seus bens antes que o evento severo ocorra.
- *Exemplo Prático (Luis):* "Olá, João! Identificamos previsão de chuva intensa. Como medida preventiva, recomendamos verificar calhas e retirar objetos expostos."

## ⚙️ Arquitetura e Lógica do Sistema
- **Mapeamento do Fluxo:** Coleta de dados climáticos -> Identificação de risco na região -> Geração do comunicado via regras de negócio -> Despacho da mensagem.
- **Dashboard de Visualização:** Criação de um painel interativo exibindo um mapa com clientes fictícios (com endereços aleatórios) para validar a aplicação (Rodrigo Costa).
- **Motor de Regras ("Se/Senão"):** A IA ou lógica do sistema cruzará os dados do clima (ex: granizo) com os dados da apólice (ex: seguro auto) para definir qual alerta enviar.
- **Foco Regional:** Os alertas são hiper-segmentados, enviados apenas para os clientes que estão na zona de perigo rastreada pelo agente.

## ⚠️ Decisões Técnicas e Pontos de Atenção
- **Evitar APIs Pagas (Risco Financeiro):** Foi relatado um caso real (Rodrigo Costa) de cobrança surpresa de R$ 80.000 pelo uso indevido da API do Google Maps.
- **Alternativa de Mapa:** Utilização do **OpenStreetMap** (gratuito e open-source) para geolocalização.
- **Alternativa de Clima (Sugestão):** Utilização da API do **OpenWeatherMap** (Plano Gratuito) como a melhor alternativa para capturar previsões por coordenadas (Latitude/Longitude) de forma segura e sem custos.

## 📌 Referências Reais no Mercado
- A dinâmica se assemelha aos alertas enviados por SMS pela **Defesa Civil**, que serve como inspiração de usabilidade.
- Oportunidade de **Inovação**: A equipe notou que é raro (ou inexistente) ver seguradoras aplicando isso de forma estruturada e massificada no mercado atual.
