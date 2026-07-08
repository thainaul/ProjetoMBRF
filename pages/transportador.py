import streamlit as st
import pandas as pd
from datetime import datetime


from components.cards import (
    metric_card,
)


from components.sections import (
    section_open,
    section_close,
)


from utils.base_inicial import (
    add_notification,
)

def tela_transportador():
    """
    Tela destinada ao Transportador.
    """

    fleet_df = st.session_state.fleet_df.copy()

    available_mask = fleet_df["Status"].str.lower().eq("online")
    pending_deliveries = int(fleet_df["Qtd de entregas"].sum())
    pending_analysis = int((fleet_df["Aprovação"] == "Pendente").sum())
    total_requests = len(fleet_df)

    # =============================
    # Cards
    # =============================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Veículos no painel",
            str(int(available_mask.sum())),
            "Disponíveis ou aprovados pelo analista",
            "🚚",
        )

    with c2:
        metric_card(
            "Entregas pendentes",
            str(pending_deliveries),
            "Volume consolidado de pendências",
            "📦",
        )

    with c3:
        metric_card(
            "Pendentes de análise",
            str(pending_analysis),
            "Aguardando decisão MBRF",
            "📝",
        )

    with c4:
        metric_card(
            "Solicitações totais",
            str(total_requests),
            "Registros na base filtrada",
            "🏢",
        )

    # =============================
    # Tabela
    # =============================

    section_open(
        "Tabela de Disponibilidade da Transportadora",
        "Baseada nos transportes ativos no Onelog. Atualize o status da frota.",
    )

    transportador_view = fleet_df[
        [
            "Placa",
            "Tipo de Veículo",
            "Transporte",
            "Qtd de viagens pendentes",
            "Status",
            "Justificativa",
        ]
    ].copy()

    edited_transportador = st.data_editor(
        transportador_view,
        hide_index=True,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "Placa": st.column_config.TextColumn(
                "Placa",
                required=True,
            ),
            "Tipo de Veículo": st.column_config.SelectboxColumn(
                "Tipo de Veículo",
                options=[
                    "Leve",
                    "VUC",
                    "Toco",
                    "Truck",
                    "Carreta",
                ],
            ),
            "Transporte": st.column_config.TextColumn("Transporte"),
            "Qtd de viagens pendentes": st.column_config.NumberColumn(
                "Qtd de viagens pendentes",
                min_value=0,
                step=1,
            ),
            "Status": st.column_config.SelectboxColumn(
                "Status",
                options=[
                    "Online",
                    "Manutenção programada",
                    "Reentrega",
                    "Indisponível",
                    "Em viagem",
                ],
            ),
            "Justificativa": st.column_config.TextColumn(
                "Justificativa",
                width="large",
            ),
        },
    )

    if st.button(
        "ENVIAR DISPONIBILIDADE",
        type="primary",
        use_container_width=True,
    ):

        for coluna in transportador_view.columns:
            st.session_state.fleet_df.loc[
                : len(edited_transportador) - 1,
                coluna,
            ] = edited_transportador[coluna].values

        st.session_state.fleet_df[
            "Última atualização"
        ] = datetime.now().strftime("%d/%m/%Y %H:%M")

        # Aprovação automática para Online
        st.session_state.fleet_df.loc[
            st.session_state.fleet_df["Status"].str.lower() == "online",
            "Aprovação",
        ] = "Aprovado"

        # Demais voltam para pendente
        st.session_state.fleet_df.loc[
            st.session_state.fleet_df["Status"].str.lower() != "online",
            "Aprovação",
        ] = (
            st.session_state.fleet_df.loc[
                st.session_state.fleet_df["Status"].str.lower() != "online",
                "Aprovação",
            ]
            .replace(
                {
                    "Aprovado": "Pendente",
                    "Reprovado": "Pendente",
                }
            )
        )

        # Histórico
        historico = st.session_state.fleet_df.copy()

        historico["Mês"] = datetime.now().strftime("%B")

        st.session_state.history_df = pd.concat(
            [
                historico,
                st.session_state.history_df,
            ],
            ignore_index=True,
        )

        add_notification(
            "Disponibilidade enviada pela transportadora."
        )

        st.success(
            "Disponibilidade enviada com sucesso!"
        )

    section_close()

    # =============================
    # Upload Cadastro
    # =============================

    col1, col2 = st.columns([1.2, 1])

    with col1:

        section_open(
            "Cadastro de Placas",
            "Importe uma planilha contendo novas placas.",
        )

        cadastro_file = st.file_uploader(
            "Selecionar planilha",
            type=["xlsx", "xls", "csv"],
        )

        if cadastro_file is not None:

            try:

                if cadastro_file.name.endswith(".csv"):
                    cadastro_df = pd.read_csv(cadastro_file)

                else:
                    cadastro_df = pd.read_excel(cadastro_file)

                st.success("Arquivo carregado com sucesso!")

                st.dataframe(
                    cadastro_df,
                    use_container_width=True,
                    hide_index=True,
                )

            except Exception as erro:
                st.error(str(erro))

        section_close()

    # =============================
    # Histórico
    # =============================

    with col2:

        section_open(
            "Histórico de Disponibilidade",
            "Exporte o histórico por mês.",
        )

        meses = ["Todos"] + list(
            pd.Series(
                st.session_state.history_df["Mês"]
            )
            .drop_duplicates()
            .astype(str)
        )

        mes = st.selectbox(
            "Selecione o mês",
            meses,
        )

        historico = st.session_state.history_df.copy()

        if mes != "Todos":
            historico = historico[
                historico["Mês"] == mes
            ]

        st.download_button(
            "Exportar Histórico",
            historico.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"historico_{mes.lower()}.csv",
            mime="text/csv",
            use_container_width=True,
        )

        section_close()