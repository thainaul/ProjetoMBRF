import streamlit as st


def section_open(
    titulo: str,
    descricao: str = None,
):
    """
    Abre uma seção visual padrão do dashboard.

    Parâmetros
    ----------
    titulo : str
        Título principal da seção.

    descricao : str
        Texto auxiliar opcional.
    """

    st.markdown(
        """
        <div class="section-card">
        """,
        unsafe_allow_html=True,
    )


    st.markdown(
        f"""
        <div class="section-title">
            {titulo}
        </div>
        """,
        unsafe_allow_html=True,
    )


    if descricao:

        st.markdown(
            f"""
            <div class="mini-note">
                {descricao}
            </div>
            """,
            unsafe_allow_html=True,
        )



def section_close():
    """
    Fecha uma seção visual.
    """

    st.markdown(
        """
        </div>
        """,
        unsafe_allow_html=True,
    )



def section_title(
    titulo: str,
    subtitulo: str = None,
):
    """
    Exibe apenas um título de seção.

    Útil para páginas que não precisam
    de uma caixa completa.
    """

    st.markdown(
        f"""
        <div class="section-title">
            {titulo}
        </div>
        """,
        unsafe_allow_html=True,
    )


    if subtitulo:

        st.markdown(
            f"""
            <div class="mini-note">
                {subtitulo}
            </div>
            """,
            unsafe_allow_html=True,
        )



def info_box(
    mensagem: str,
    tipo: str = "info",
):
    """
    Caixa de informação reutilizável.

    Tipos:
    - info
    - success
    - warning
    - error
    """

    cores = {

        "info": {
            "background": "#eff6ff",
            "border": "#2563eb",
            "text": "#1e40af",
        },

        "success": {
            "background": "#f0fdf4",
            "border": "#16a34a",
            "text": "#166534",
        },

        "warning": {
            "background": "#fefce8",
            "border": "#ca8a04",
            "text": "#854d0e",
        },

        "error": {
            "background": "#fef2f2",
            "border": "#dc2626",
            "text": "#991b1b",
        },
    }


    estilo = cores.get(
        tipo,
        cores["info"],
    )


    st.markdown(
        f"""
        <div style="
            background:{estilo['background']};
            border-left:5px solid {estilo['border']};
            padding:14px;
            border-radius:12px;
            color:{estilo['text']};
            font-weight:600;
            margin-bottom:15px;
        ">
            {mensagem}
        </div>
        """,
        unsafe_allow_html=True,
    )



def divider():

    """
    Separador visual.
    """

    st.markdown(
        """
        <hr
        style="
            border:none;
            border-top:1px solid #ececec;
            margin:20px 0;
        "
        >
        """,
        unsafe_allow_html=True,
    )



def empty_state(
    titulo: str,
    mensagem: str,
):
    """
    Tela vazia quando não existem dados.
    """

    st.markdown(
        f"""
        <div class="section-card"
             style="
                text-align:center;
                padding:40px;
             ">

            <div style="
                font-size:32px;
                margin-bottom:10px;
            ">
                📭
            </div>

            <div class="section-title">
                {titulo}
            </div>

            <div class="mini-note">
                {mensagem}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )