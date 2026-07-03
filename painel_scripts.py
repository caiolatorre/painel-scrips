"""
Painel de Scripts - Template inicial em Streamlit
---------------------------------------------------
Como usar:
1. Instale as dependências:   pip install streamlit pandas
2. Rode com:                  streamlit run painel_scripts.py
3. Substitua as funções de exemplo (rodar_script_1, rodar_script_2, ...)
   pelo conteúdo real dos seus scripts do Colab.

Estrutura: cada "script" vira uma função Python normal. O painel lateral
lista os scripts disponíveis; ao clicar em "Rodar", a função é chamada
e o resultado aparece na área principal.
"""

import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Painel de Scripts", layout="wide")

# ---------------------------------------------------------------------
# 1) DEFINA SEUS SCRIPTS AQUI
#    Cada função recebe os parâmetros que precisar e retorna algo
#    (DataFrame, texto, número, etc.) para ser exibido.
# ---------------------------------------------------------------------

def rodar_script_1(qtd_linhas: int) -> pd.DataFrame:
    """Exemplo: gera um DataFrame fake. Troque pelo seu processamento real."""
    time.sleep(1)  # simula processamento
    df = pd.DataFrame({
        "id": range(1, qtd_linhas + 1),
        "valor": [i * 1.5 for i in range(1, qtd_linhas + 1)],
    })
    return df


def rodar_script_2(texto: str) -> str:
    """Exemplo: processa um texto. Troque pela chamada de API/lógica real."""
    time.sleep(1)
    return f"Resultado processado para: '{texto}' ({len(texto)} caracteres)"


def rodar_script_3() -> str:
    """Exemplo simples sem parâmetros."""
    time.sleep(1)
    return "Script 3 executado com sucesso!"


# ---------------------------------------------------------------------
# 2) CADASTRO DOS SCRIPTS NO PAINEL
#    Cada entrada define: nome exibido, descrição e a função a chamar.
# ---------------------------------------------------------------------

SCRIPTS = {
    "Script 1 - Gerar tabela": {
        "descricao": "Gera uma tabela de exemplo com N linhas.",
        "funcao": "script_1",
    },
    "Script 2 - Processar texto": {
        "descricao": "Processa um texto de entrada.",
        "funcao": "script_2",
    },
    "Script 3 - Tarefa simples": {
        "descricao": "Executa uma tarefa sem parâmetros de entrada.",
        "funcao": "script_3",
    },
}

# ---------------------------------------------------------------------
# 3) INTERFACE
# ---------------------------------------------------------------------

st.sidebar.title("📋 Meus Scripts")
escolha = st.sidebar.radio("Selecione um script:", list(SCRIPTS.keys()))

st.sidebar.markdown("---")
st.sidebar.caption(SCRIPTS[escolha]["descricao"])

st.title("🧰 Painel de Scripts")
st.subheader(escolha)
st.write(SCRIPTS[escolha]["descricao"])

st.divider()

# Roteamento simples: cada script pode ter seus próprios inputs
if SCRIPTS[escolha]["funcao"] == "script_1":
    qtd = st.number_input("Quantidade de linhas", min_value=1, max_value=1000, value=10)
    if st.button("▶️ Rodar Script 1"):
        with st.spinner("Processando..."):
            resultado = rodar_script_1(qtd)
        st.success("Concluído!")
        st.dataframe(resultado, use_container_width=True)
        st.download_button(
            "⬇️ Baixar como CSV",
            resultado.to_csv(index=False).encode("utf-8"),
            file_name="resultado_script1.csv",
        )

elif SCRIPTS[escolha]["funcao"] == "script_2":
    texto = st.text_area("Digite o texto de entrada")
    if st.button("▶️ Rodar Script 2"):
        if not texto.strip():
            st.warning("Digite algum texto antes de rodar.")
        else:
            with st.spinner("Processando..."):
                resultado = rodar_script_2(texto)
            st.success("Concluído!")
            st.write(resultado)

elif SCRIPTS[escolha]["funcao"] == "script_3":
    if st.button("▶️ Rodar Script 3"):
        with st.spinner("Processando..."):
            resultado = rodar_script_3()
        st.success(resultado)

st.divider()
st.caption("Template inicial — adicione novos scripts em SCRIPTS e crie a lógica de interface correspondente acima.")
