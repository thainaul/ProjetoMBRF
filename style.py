import streamlit as st


# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

def configurar_pagina():

    st.set_page_config(
        page_title="Dashboard Executivo de Disponibilidade de Frota - MBRF",
        page_icon="🚚",
        layout="wide",
        initial_sidebar_state="collapsed",
    )


# ============================================================
# CSS GLOBAL
# ============================================================

def aplicar_estilo():

    st.markdown(
        """

        <style>

        /* =====================================================
           VARIÁVEIS DE CORES
        ===================================================== */

        :root {

            --orange: #ff6a13;
            --purple: #6f42c1;
            --blue: #2563eb;

            --black: #111111;
            --gray: #6b7280;

            --line: #ececec;
            --soft: #f8f8fa;

            --green: #16a34a;
            --yellow: #ca8a04;
            --red: #dc2626;
        }



        /* =====================================================
           CONFIGURAÇÃO GERAL
        ===================================================== */

        html,
        body,
        [class*="css"] {

            font-family:
                Inter,
                Arial,
                sans-serif;

            color: var(--black);

        }



        .block-container {

            padding-top:1.2rem;
            padding-bottom:2rem;

            max-width:1400px;

        }



        /* Remove espaçamentos excessivos */

        .stMarkdown {

            margin-bottom:0.5rem;

        }



        /* =====================================================
           HEADER / HERO
        ===================================================== */


        .hero {

            background:

            linear-gradient(
                90deg,
                rgba(255,106,19,0.10),
                rgba(111,66,193,0.10),
                rgba(37,99,235,0.10)
            );


            border:1px solid #ededed;

            border-radius:22px;

            padding:22px 26px;

            margin-bottom:18px;

        }



        .hero h1 {

            font-size:28px;

            margin:0;

            color:var(--black);

            font-weight:800;

        }



        .hero p {

            margin-top:8px;

            color:#444;

            font-size:14px;

        }




        /* =====================================================
           CARDS DE MÉTRICAS
        ===================================================== */


        .metric-card {

            background:white;

            border:1px solid var(--line);

            border-radius:22px;

            padding:18px;

            box-shadow:

            0 8px 24px rgba(17,17,17,0.04);

            height:100%;

        }



        .metric-topline {

            height:5px;

            border-radius:999px;


            background:

            linear-gradient(
                90deg,
                var(--orange),
                var(--purple),
                var(--blue)
            );


            margin:

            -18px
            -18px
            12px
            -18px;

        }



        .metric-label {

            font-size:12px;

            font-weight:700;

            letter-spacing:0.14em;

            color:#5f6b7a;

            text-transform:uppercase;

        }



        .metric-value {

            font-size:22px;

            font-weight:800;

            margin-top:10px;

            color:var(--black);

        }



        .metric-desc {

            font-size:13px;

            color:#637083;

            margin-top:6px;

        }





        /* =====================================================
           SEÇÕES
        ===================================================== */


        .section-card {

            background:white;

            border:

            1px solid var(--line);


            border-radius:22px;


            padding:18px;


            box-shadow:

            0 8px 24px rgba(17,17,17,0.04);


            margin-bottom:16px;

        }




        .section-title {

            font-size:18px;

            font-weight:800;

            margin-bottom:12px;

            color:var(--black);

        }




        .mini-note {

            color:#64748b;

            font-size:13px;

            margin-top:-4px;

            margin-bottom:10px;

        }





        /* =====================================================
           BOTÕES STREAMLIT
        ===================================================== */


        div.stButton > button {


            border-radius:14px;


            border:

            1px solid #dfe3eb;


            background:white;


            color:var(--black);


            font-weight:700;


            min-height:46px;


            transition:0.2s;


        }



        div.stButton > button:hover {


            border-color:var(--blue);


            color:var(--blue);


        }




        /* Botão principal */


        button[kind="primary"] {


            background:

            linear-gradient(
                90deg,
                var(--orange),
                var(--purple)
            );


            color:white;


            border:none;


        }




        /* =====================================================
           DOWNLOAD
        ===================================================== */


        div.stDownloadButton > button {


            border-radius:14px;


            font-weight:700;


            min-height:42px;


            border:

            1px solid #dfe3eb;


            background:white;


            color:var(--black);


        }





        /* =====================================================
           DATAFRAME
        ===================================================== */


        div[data-testid="stDataFrame"] {


            border-radius:16px;


            overflow:hidden;


        }





        /* =====================================================
           INPUTS
        ===================================================== */


        input,
        textarea {


            border-radius:12px !important;


        }




        /* =====================================================
           BADGES
        ===================================================== */


        .status-badge {


            display:inline-block;


            padding:6px 10px;


            border-radius:999px;


            font-size:12px;


            font-weight:700;


        }




        /* =====================================================
           FOOTER
        ===================================================== */


        .footer-note {


            color:#6b7280;


            font-size:12px;


            margin-top:8px;


        }


        </style>

        """,
        unsafe_allow_html=True,
    )