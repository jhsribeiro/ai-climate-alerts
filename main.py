from dotenv import load_dotenv
import os
from graph.workflow import create_workflow

def main():
    load_dotenv()
    
    # Validação rápida de chaves
    if not os.getenv("GOOGLE_API_KEY"):
        print("AVISO: GOOGLE_API_KEY não encontrada. As mensagens geradas podem falhar se não houver autenticação.")
    
    print("===========================================")
    print("Iniciando Plataforma de Alertas Preventivos")
    print("===========================================\n")
    
    app = create_workflow()
    
    # Executa o grafo
    print("Executando pipeline de agentes...")
    final_state = app.invoke({})
    
    print("\n===========================================")
    print("Resumo da Execução:")
    print(f"Segurados Analisados: {len(final_state.get('policyholders', []))}")
    print(f"Alertas Gerados: {len(final_state.get('generated_alerts', []))}")
    print("===========================================\n")
    print("Execute 'streamlit run dashboard/app.py' para visualizar a interface gráfica.")

if __name__ == "__main__":
    main()
