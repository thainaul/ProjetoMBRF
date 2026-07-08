import streamlit as st
from datetime import datetime


from components.cards import (
    metric_card,
)


from components.sections import (
    section_open,
    section_close,
)


from utils.base_inicial import (
    compute_summary,
    add_notification,
)

def tela_mbrf():
    """
    Tela de Aprovações MBRF
    """

    dashboard_df = st.session_state.fleet_df.copy()

    approved_condition = (
        (dashboard_df["Aprovação"] == "Aprovado")
        | (dashboard_df["Status"].str.lower() == "online")
    )

    pending_condition = (
        (dashboard_df["Aprovação"] == "Pendente")
        & (~dashboard_df["Status"].str.lower().eq("online"))
    )

    total_transportadoras = dashboard_df["Transportador"].nunique()
    total_veiculos = len(dashboard_df)
    total_aprovados = int(approved_condition.sum())
    total_pendentes = int(pending_condition.sum())

    # ==========================================================
    # Cards
    # ==========================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "Transportadoras Ativas",
            str(total_transportadoras),
            "Bases recebidas",
            "🏢",
        )

    with col2:
        metric_card(
            "Veículos Monitorados",
            str(total_veiculos),
            "Monitoramento em tempo real",
            "🚛",
        )

    with col3:
        metric_card(
            "Veículos Aprovados",
            str(total_aprovados),
            "Online ou aprovados",
            "✅",
        )

    with col4:
        metric_card(
            "Pendentes",
            str(total_pendentes),
            "Aguardando decisão",
            "⏳",
        )

    # ==========================================================
    # Resumo
    # ==========================================================

    section_open(
        "Resumo por Transportadora",
        "Consolidado executivo da disponibilidade da frota.",
    )

    resumo_df = compute_summary(dashboard_df)

    st.dataframe(
        resumo_df,
        use_container_width=True,
        hide_index=True,
    )

    section_close()

    # ==========================================================
    # Central de Aprovação
    # ==========================================================

    section_open(
        "Central de Aprovação",
        "Analise os veículos pendentes.",
    )

    central_df = dashboard_df.loc[
        dashboard_df["Status"].str.lower() != "online",
        [
            "Transportador",
            "Placa",
            "Tipo de Veículo",
            "Capacidade",
            "Transporte",
            "Qtd de entregas",
            "Status",
            "Justificativa",
            "Aprovação",
        ],
    ].copy()

    central_df["Decisão"] = central_df["Aprovação"].replace(
        {
            "Pendente": "Aprovar",
            "Aprovado": "Aprovar",
            "Reprovado": "Reprovar",
        }
    )

    edited_df = st.data_editor(
        central_df,
        hide_index=True,
        use_container_width=True,
        num_rows="fixed",
        column_config={
            "Decisão": st.column_config.SelectboxColumn(
                "Decisão",
                options=[
                    "Aprovar",
                    "Reprovar",
                ],
            ),
            "Qtd de entregas": st.column_config.NumberColumn(
                "Qtd de entregas",
                min_value=0,
                step=1,
            ),
            "Justificativa": st.column_config.TextColumn(
                "Justificativa",
                width="large",
            ),
        },
    )

    if st.button(
        "ATUALIZAR CENTRAL",
        type="primary",
        use_container_width=True,
    ):

        for _, row in edited_df.iterrows():

            idx = st.session_state.fleet_df.index[
                (
                    st.session_state.fleet_df["Placa"]
                    == row["Placa"]
                )
                &
                (
                    st.session_state.fleet_df["Transportador"]
                    == row["Transportador"]
                )
            ]

            if len(idx):

                st.session_state.fleet_df.loc[
                    idx,
                    "Aprovação",
                ] = (
                    "Aprovado"
                    if row["Decisão"] == "Aprovar"
                    else "Reprovado"
                )

                st.session_state.fleet_df.loc[
                    idx,
                    "Justificativa",
                ] = row["Justificativa"]

                st.session_state.fleet_df.loc[
                    idx,
                    "Última atualização",
                ] = datetime.now().strftime("%d/%m/%Y %H:%M")

        add_notification(
            "Central de aprovações atualizada pela MBRF."
        )

        st.success(
            "Central atualizada com sucesso."
        )

    section_close()

    # ==========================================================
    # Notificações
    # ==========================================================

    col_notif, col_email = st.columns([1.1, 1])

    with col_notif:

        section_open(
            "Notificações",
            "Últimas atualizações recebidas.",
        )

        st.dataframe(
            {
                "Notificação": st.session_state.notifications[:12]
            },
            hide_index=True,
            use_container_width=True,
        )

        section_close()

    # ==========================================================
    # Comunicação
    # ==========================================================

    with col_email:

        section_open(
            "Envio de Comunicação",
            "Simulação de envio de e-mail.",
        )

        email = st.text_input(
            "E-mail",
            placeholder="operacao@transportadora.com",
        )

        mensagem = st.text_area(
            "Mensagem",
            height=180,
        )

        if st.button(
            "ENVIAR E-MAIL",
            use_container_width=True,
        ):

            if email and mensagem.strip():

                add_notification(
                    f"E-mail preparado para {email}."
                )

                st.success(
                    "Fluxo de envio executado com sucesso."
                )

            else:

                st.warning(
                    "Informe um e-mail e uma mensagem."
                )

        section_close()