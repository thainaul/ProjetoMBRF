import streamlit as st


def render_header():
    """
    Renderiza o cabeçalho principal
    e controla a navegação do dashboard.
    """

    st.markdown(
        """
        <div class="hero">

            <h1>
                Dashboard Executivo de Disponibilidade de Frota - MBRF
            </h1>

            <p>
                Painel web em Streamlit com visão da transportadora
                e central executiva de aprovações MBRF.
            </p>

        </div>
        """,
        unsafe_allow_html=True,
    )


def render_navigation():
    """
    Renderiza os botões de navegação
    entre as visões do sistema.
    """

    if "active_view" not in st.session_state:
        st.session_state.active_view = "transportador"


    coluna1, coluna2 = st.columns(2)


    with coluna1:

        if st.button(
            "🚚 Visão Transportador",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.active_view == "transportador"
                else "secondary"
            ),
        ):

            st.session_state.active_view = "transportador"



    with coluna2:

        if st.button(
            "🏢 Visão de Aprovações MBRF",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.active_view == "mbrf"
                else "secondary"
            ),
        ):

            st.session_state.active_view = "mbrf"



def header_completo():
    """
    Renderiza o cabeçalho completo.
    
    Usado diretamente no app.py.
    """

    render_header()

    render_navigation()