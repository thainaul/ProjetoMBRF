from io import BytesIO
import pandas as pd


def dataframe_para_excel(dataframes: dict) -> bytes:
    """
    Converte um ou mais DataFrames em um único arquivo Excel.

    Parâmetros
    ----------
    dataframes : dict
        Dicionário contendo:
        {
            "Nome_da_Aba": dataframe,
            ...
        }

    Retorno
    -------
    bytes
        Arquivo Excel em memória.
    """

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        for nome_aba, df in dataframes.items():

            if df is None or df.empty:
                continue

            df.to_excel(
                writer,
                sheet_name=nome_aba[:31],
                index=False
            )

    output.seek(0)

    return output.getvalue()


def exportar_frota(fleet_df):
    """
    Exporta apenas a base da frota.
    """

    return dataframe_para_excel(
        {
            "Base_Frota": fleet_df
        }
    )


def exportar_historico(history_df):
    """
    Exporta apenas o histórico.
    """

    return dataframe_para_excel(
        {
            "Historico": history_df
        }
    )


def exportar_resumo(resumo_df):
    """
    Exporta apenas o resumo executivo.
    """

    return dataframe_para_excel(
        {
            "Resumo_Transportadora": resumo_df
        }
    )


def exportar_dashboard(
    fleet_df,
    resumo_df,
    history_df,
):
    """
    Exporta todas as informações do dashboard
    em um único arquivo Excel.
    """

    return dataframe_para_excel(
        {
            "Base_Frota": fleet_df,
            "Resumo_Transportadora": resumo_df,
            "Historico": history_df,
        }
    )