import streamlit as st

# Configuração da página
st.set_page_config(page_title="Calculadora de IMC Profissional", page_icon="⚖️")

st.title("⚖️ Sistema de Gestão de IMC")
st.markdown("Preencha os dados abaixo para obter o diagnóstico detalhado.")

# Interface lateral para entrada de dados
with st.sidebar:
    st.header("Dados do Paciente")
    nome = st.text_input("Nome do Paciente", value="João")
    peso = st.number_input(f"Peso de {nome} (kg)", min_value=1.0, max_value=500.0, value=70.0, step=0.1)
    altura = st.number_input(f"Altura de {nome} (m)", min_value=0.5, max_value=3.0, value=1.70, step=0.01)

# Cálculo do IMC
if altura > 0:
    imc = peso / (altura ** 2)
    
    st.subheader(f"Relatório para: {nome}")
    
    # Criando colunas para um visual mais limpo
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("IMC Calculado", f"{imc:.2f}")
    
    # Lógica de classificação
    if imc < 18.5:
        estado, cor, info = "BAIXO", "orange", "Abaixo do peso. Precisa aumentar ingestão calórica."
    elif imc < 25:
        estado, cor, info = "NORMAL", "green", "Peso ideal. Manter hábitos saudáveis."
    elif imc < 30:
        estado, cor, info = "ALTO", "orange", "Sobrepeso. Iniciar reeducação alimentar."
    else:
        estado, cor, info = "MUITO ALTO", "red", "Obesidade. Recomenda-se acompanhamento médico."

    with col2:
        st.markdown(f"**Estado:** :{cor}[{estado}]")
    
    st.info(f"**Diagnóstico:** {info}")

    # Tabela de referência
    with st.expander("Ver Tabela de Referência OMS"):
        st.write("""
        | IMC | Classificação |
        | :--- | :--- |
        | Abaixo de 18,5 | Abaixo do peso |
        | 18,5 a 24,9 | Peso Normal |
        | 25,0 a 29,9 | Sobrepeso |
        | 30,0 ou mais | Obesidade |
        """)