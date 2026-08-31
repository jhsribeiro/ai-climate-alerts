def get_alert_prompt(nome: str, tipo_seguro: str, evento: str, descricao: str) -> str:
    prompt = f"""
    Gere uma mensagem curta (máximo 3 frases) de alerta preventivo para envio via mensagem de texto.
    
    Dados do cliente:
    - Nome: {nome}
    - Tipo de Seguro: {tipo_seguro}
    
    Condição Climática na região do cliente:
    - Evento: {evento}
    - Detalhes: {descricao}
    
    Instruções:
    - Seja empático e demonstre cuidado.
    - Foque em uma dica **prática e acionável** para proteger a vida e o patrimônio coberto pelo seguro.
    - Se for Seguro Automóvel e envolver Granizo, sugira estacionamento coberto.
    - Se for Seguro Residencial e envolver Chuva Intensa, sugira verificar calhas e ralos.
    - Não pareça um robô alarmista, aja como um parceiro de gestão de risco da seguradora.
    """
    return prompt
