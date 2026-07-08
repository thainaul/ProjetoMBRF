import streamlit as st

from utils.base_inicial import compute_summary
from utils.excel import exportar_dashboard


def tela_exportacao():
    """
    Área responsável pela exportação dos dados do dashboard.
    """

    with st.expander(
        "📥 Exportação Executiva do Painel",
        expanded=False,
    ):

        export_bytes = exportar_dashboard(
            st.session_state.fleet_df,
            compute_summary(
                st.session_state.fleet_df
            ),
            st.session_state.history_df,
        )

        st.download_button(
            label="Baixar Base Executiva em Excel",
            data=export_bytes,
            file_name="dashboard_disponibilidade_frota_mbrf.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

        st.caption(
            "Protótipo preparado para integração com banco de dados, APIs corporativas ou Onelog."
        )