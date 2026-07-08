import streamlit as st
import pandas as pd
from datetime import datetime



# ============================================================
# BASE INICIAL DE VEÍCULOS
# ============================================================

def seed_data():

    return pd.DataFrame(

        [

            {
                "Transportador": "Transvuc",
                "Placa": "JQX-4A21",
                "Tipo de Veículo": "VUC",
                "Capacidade": "3,5 ton",
                "Transporte": "TR-001258",
                "Qtd de viagens pendentes": 3,
                "Qtd de entregas": 8,
                "Status": "Online",
                "Justificativa": "Disponível para roteirização",
                "Aprovação": "Aprovado",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

            {
                "Transportador": "Transvuc",
                "Placa": "PKD-9B77",
                "Tipo de Veículo": "Truck",
                "Capacidade": "10 ton",
                "Transporte": "TR-001261",
                "Qtd de viagens pendentes": 4,
                "Qtd de entregas": 12,
                "Status": "Manutenção programada",
                "Justificativa": "Revisão preventiva agendada",
                "Aprovação": "Pendente",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

            {
                "Transportador": "RodoBahia",
                "Placa": "QTE-8F90",
                "Tipo de Veículo": "Toco",
                "Capacidade": "6 ton",
                "Transporte": "TR-001310",
                "Qtd de viagens pendentes": 2,
                "Qtd de entregas": 6,
                "Status": "Em viagem",
                "Justificativa": "Veículo em rota de entrega",
                "Aprovação": "Pendente",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

            {
                "Transportador": "Via Cargas",
                "Placa": "RNV-2C18",
                "Tipo de Veículo": "Carreta",
                "Capacidade": "27 ton",
                "Transporte": "TR-001355",
                "Qtd de viagens pendentes": 1,
                "Qtd de entregas": 4,
                "Status": "Reentrega",
                "Justificativa": "Cliente solicitou nova janela",
                "Aprovação": "Pendente",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

            {
                "Transportador": "Via Cargas",
                "Placa": "SKL-7D55",
                "Tipo de Veículo": "VUC",
                "Capacidade": "3 ton",
                "Transporte": "TR-001366",
                "Qtd de viagens pendentes": 5,
                "Qtd de entregas": 15,
                "Status": "Indisponível",
                "Justificativa": "Motorista sem cobertura na escala",
                "Aprovação": "Pendente",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

            {
                "Transportador": "Transvuc",
                "Placa": "ABC-1D23",
                "Tipo de Veículo": "Leve",
                "Capacidade": "1,5 ton",
                "Transporte": "TR-001378",
                "Qtd de viagens pendentes": 1,
                "Qtd de entregas": 3,
                "Status": "Online",
                "Justificativa": "Operação regular",
                "Aprovação": "Aprovado",
                "Última atualização": datetime.now().strftime("%d/%m/%Y %H:%M"),
            },

        ]

    )



# ============================================================
# HISTÓRICO
# ============================================================

def seed_history(base_df):

    historico = []

    meses = [
        "Janeiro",
        "Fevereiro",
        "Março",
        "Abril",
    ]


    for i, mes in enumerate(meses, start=1):

        temp = base_df.copy()

        temp["Mês"] = mes

        temp["Última atualização"] = (
            f"0{i}/04/2026 08:30"
        )

        historico.append(temp)



    return pd.concat(
        historico,
        ignore_index=True
    )



# ============================================================
# INICIALIZAÇÃO DO SISTEMA
# ============================================================

def inicializar_dados():

    if "fleet_df" not in st.session_state:

        st.session_state.fleet_df = seed_data()



    if "history_df" not in st.session_state:

        st.session_state.history_df = seed_history(
            st.session_state.fleet_df
        )



    if "active_view" not in st.session_state:

        st.session_state.active_view = "transportador"



    if "notifications" not in st.session_state:

        st.session_state.notifications = [

            "Transvuc enviou 2 atualizações de disponibilidade.",

            "Via Cargas possui 1 veículo aguardando decisão MBRF.",

            "RodoBahia atualizou status de frota há menos de 5 minutos.",

        ]



# ============================================================
# NOTIFICAÇÕES
# ============================================================

def add_notification(message):

    horario = datetime.now().strftime(
        "%d/%m/%Y %H:%M"
    )


    st.session_state.notifications.insert(

        0,

        f"[{horario}] {message}"

    )



# ============================================================
# RESUMO EXECUTIVO
# ============================================================

def compute_summary(df):

    aprovado = (

        (df["Aprovação"] == "Aprovado")

        |

        (df["Status"].str.lower() == "online")

    )


    pendente = ~aprovado



    resumo = (

        df.groupby(
            "Transportador"
        )

        .agg(

            **{

                "Qtd. de Veículos":
                    ("Placa", "count"),


                "Qtd. de veículos aprovados":
                    (
                        "Placa",
                        lambda x:
                        aprovado.loc[x.index].sum()
                    ),


                "Qtd. de veículos pendentes":
                    (
                        "Placa",
                        lambda x:
                        pendente.loc[x.index].sum()
                    ),

            }

        )

        .reset_index()

    )


    return resumo