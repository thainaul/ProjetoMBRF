import streamlit as st


def metric_card(
    titulo: str,
    valor: str,
    descricao: str,
    emoji: str = "📊",
):
    """
    Card padrão para exibição de indicadores.

    Parâmetros
    ----------
    titulo : str
        Nome do indicador.

    valor : str
        Valor principal.

    descricao : str
        Texto complementar.

    emoji : str
        Ícone exibido no topo do card.
    """

    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-topline"></div>

            <div style="font-size:24px;">
                {emoji}
            </div>

            <div class="metric-label">
                {titulo}
            </div>

            <div class="metric-value">
                {valor}
            </div>

            <div class="metric-desc">
                {descricao}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


def info_card(
    titulo: str,
    conteudo: str,
):
    """
    Card simples para exibição de informações.
    """

    st.markdown(
        f"""
        <div class="section-card">

            <div class="section-title">
                {titulo}
            </div>

            <div class="mini-note">
                {conteudo}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


def status_badge(
    status: str,
):
    """
    Exibe um selo colorido conforme o status.
    """

    status_lower = status.lower()

    if status_lower == "online":
        cor = "#16a34a"
        fundo = "#dcfce7"

    elif status_lower == "pendente":
        cor = "#ca8a04"
        fundo = "#fef9c3"

    elif status_lower == "aprovado":
        cor = "#2563eb"
        fundo = "#dbeafe"

    elif status_lower == "reprovado":
        cor = "#dc2626"
        fundo = "#fee2e2"

    elif status_lower == "indisponível":
        cor = "#dc2626"
        fundo = "#fee2e2"

    elif status_lower == "manutenção programada":
        cor = "#ea580c"
        fundo = "#ffedd5"

    elif status_lower == "em viagem":
        cor = "#7c3aed"
        fundo = "#ede9fe"

    else:
        cor = "#374151"
        fundo = "#f3f4f6"

    st.markdown(
        f"""
        <span
            style="
                background:{fundo};
                color:{cor};
                padding:6px 12px;
                border-radius:20px;
                font-size:12px;
                font-weight:700;
            "
        >
            {status}
        </span>
        """,
        unsafe_allow_html=True,
    )


def dashboard_cards(cards):
    """
    Renderiza vários cards automaticamente.

    Exemplo:

    cards = [
        ("Veículos", "12", "Total cadastrado", "🚚"),
        ("Pendentes", "5", "Aguardando análise", "⏳"),
    ]

    dashboard_cards(cards)
    """

    colunas = st.columns(len(cards))

    for coluna, card in zip(colunas, cards):

        with coluna:

            metric_card(
                titulo=card[0],
                valor=card[1],
                descricao=card[2],
                emoji=card[3],
            )