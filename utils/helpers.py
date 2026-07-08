import streamlit as st
import pandas as pd
from datetime import datetime


def atualizar_data():
    """
    Retorna a data e hora atual formatada.
    """
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def atualizar_frota(df_editado):
    """
    Atualiza os dados da frota no Session State.
    """

    colunas = [
        "Placa",
        "Tipo de Veículo",
        "Transporte",
        "Qtd de viagens pendentes",
        "Status",
        "Justificativa",
    ]

    for coluna in colunas:
        st.session_state.fleet_df.loc[
            : len(df_editado) - 1,
            coluna,
        ] = df_editado[coluna].values

    st.session_state.fleet_df["Última atualização"] = atualizar_data()


def aprovar_automaticamente():
    """
    Aprova automaticamente veículos Online e
    retorna os demais para Pendente.
    """

    online = st.session_state.fleet_df["Status"].str.lower() == "online"

    st.session_state.fleet_df.loc[
        online,
        "Aprovação",
    ] = "Aprovado"

    st.session_state.fleet_df.loc[
        ~online,
        "Aprovação",
    ] = (
        st.session_state.fleet_df.loc[
            ~online,
            "Aprovação",
        ].replace(
            {
                "Aprovado": "Pendente",
                "Reprovado": "Pendente",
            }
        )
    )


def adicionar_historico():
    """
    Adiciona o estado atual da frota ao histórico.
    """

    historico = st.session_state.fleet_df.copy()

    historico["Mês"] = datetime.now().strftime("%B")

    st.session_state.history_df = pd.concat(
        [
            historico,
            st.session_state.history_df,
        ],
        ignore_index=True,
    )


def atualizar_aprovacao_mbrf(df_aprovacao):
    """
    Atualiza a decisão tomada pela MBRF.
    """

    for _, row in df_aprovacao.iterrows():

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
            ] = atualizar_data()


def obter_resumo():
    """
    Retorna alguns indicadores gerais da frota.
    """

    df = st.session_state.fleet_df

    return {
        "total_veiculos": len(df),
        "transportadoras": df["Transportador"].nunique(),
        "online": int(df["Status"].str.lower().eq("online").sum()),
        "pendentes": int((df["Aprovação"] == "Pendente").sum()),
        "entregas": int(df["Qtd de entregas"].sum()),
    }