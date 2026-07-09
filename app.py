import streamlit as st


# ============================================================
# CONFIGURAÇÕES VISUAIS
# ============================================================

from style import (
    configurar_pagina,
    aplicar_estilo,
)


# ============================================================
# BASE DE DADOS
# ============================================================

from utils.base_inicial import (
    inicializar_dados,
)

# ============================================================
# COMPONENTES
# ============================================================

from components.header import (
    header_completo,
)


# ============================================================
# PÁGINAS
# ============================================================

from pages.transportador import (
    tela_transportador,
)

from pages.mbrf import (
    tela_mbrf,
)

from pages.exportacao import (
    tela_exportacao,
)



# ============================================================
# INICIALIZAÇÃO
# ============================================================

def iniciar_app():

    # Configuração Streamlit
    configurar_pagina()

    # Aplicação do CSS
    aplicar_estilo()


    # Inicialização da base
    inicializar_dados()



# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

def main():


    iniciar_app()


    # Cabeçalho e navegação

    header_completo()



    # Controle das páginas

    if st.session_state.active_view == "transportador":

        tela_transportador()


    elif st.session_state.active_view == "mbrf":

        tela_mbrf()



    # Exportação disponível em todas as telas

    tela_exportacao()



# ============================================================
# START
# ============================================================

if __name__ == "__main__":

    main()
