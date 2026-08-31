import streamlit as st
import folium
from streamlit_folium import st_folium
import json
import os
import sys

# Adiciona o diretório raiz ao path para importação
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from graph.workflow import create_workflow

st.set_page_config(page_title="InsurTech Alerts", layout="wide")

st.title("🛡️ Dashboard Proativo de Alertas Climáticos")
st.markdown("Monitoramento de riscos meteorológicos e disparo de ações preventivas.")

@st.cache_data
def load_data():
    filepath = os.path.join(os.path.dirname(__file__), "..", "data", "policyholders_mock.json")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

policyholders = load_data()

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Mapa de Clientes")
    # Centro do Brasil
    m = folium.Map(location=[-15.7801, -47.9292], zoom_start=4)
    
    for ph in policyholders:
        folium.Marker(
            [ph["lat"], ph["lon"]],
            popup=f"{ph['nome']} - {ph['tipo_seguro']}",
            tooltip=ph['cidade']
        ).add_to(m)
        
    st_folium(m, width=800, height=500)

with col2:
    st.subheader("Ações")
    if st.button("Executar Motor de Regras e Gerar Alertas", type="primary"):
        with st.spinner("Analisando clima e executando LLM..."):
            app = create_workflow()
            final_state = app.invoke({})
            
            st.success("Análise concluída!")
            st.write(f"Alertas gerados: {len(final_state.get('generated_alerts', []))}")
            
            st.session_state["final_state"] = final_state

if "final_state" in st.session_state:
    st.divider()
    st.subheader("Mensagens Geradas (Gemini 3.5 Flash Lite)")
    
    final_state = st.session_state["final_state"]
    alerts = final_state.get("generated_alerts", [])
    
    if not alerts:
        st.info("Nenhum cliente em zona de risco no momento.")
    else:
        for alert in alerts:
            ph = next((p for p in policyholders if p["id"] == alert.policyholder_id), None)
            if ph:
                with st.expander(f"Alerta para: {ph['nome']} ({ph['cidade']} - Seguro {ph['tipo_seguro']})"):
                    st.markdown(f"**Canal:** {alert.canal.upper()}")
                    st.info(alert.mensagem)
