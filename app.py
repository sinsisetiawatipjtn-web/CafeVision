import streamlit as st
from dataset_generator import generate_dataset
from modules.certainty import calculate_saw
from modules.risk import calculate_risk
from modules.uncertainty import calculate_uncertainty
from modules.probability import calculate_probability
from modules.utility import calculate_utility
from modules.simulation import monte_carlo_simulation
from modules.dss import calculate_dss
from modules.excel_report import generate_excel_report

import pandas as pd
import plotly.express as px

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="CafeVision",
    page_icon="☕",
    layout="wide"
)

# ==================================================
# HEADER
# ==================================================

st.title("☕ CafeVision")
st.subheader(
    "Smart Decision Support System for Cafe Expansion"
)

# ==================================================
# SIDEBAR MENU
# ==================================================

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Dataset Manager",
        "Certainty",
        "Risk",
        "Uncertainty",
        "Probability",
        "Utility",
        "Simulation",
        "What If Analysis",
        "DSS Recommendation"
    ]
)

# ==================================================
# DASHBOARD
# ==================================================

if menu == "Dashboard":

    st.header("📊 Dashboard")

    if "dataset" not in st.session_state:

        st.warning(
            "Silakan generate atau upload dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        total_lokasi = len(df)

        total_berhasil = (
            df["Status_Cabang"] == "Berhasil"
        ).sum()

        total_gagal = (
            df["Status_Cabang"] == "Gagal"
        ).sum()

        avg_profit = (
            df["Profit_Bulanan"]
        ).mean()

        # KPI CARDS

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Lokasi",
            total_lokasi
        )

        c2.metric(
            "Cabang Berhasil",
            total_berhasil
        )

        c3.metric(
            "Cabang Gagal",
            total_gagal
        )

        c4.metric(
            "Avg Profit",
            round(avg_profit, 2)
        )

        st.divider()

        # HISTOGRAM PROFIT

        fig_profit = px.histogram(
            df,
            x="Profit_Bulanan",
            nbins=25,
            title="Distribusi Profit Bulanan"
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True
        )

        # PIE STATUS

        status_count = (
            df["Status_Cabang"]
            .value_counts()
            .reset_index()
        )

        status_count.columns = [
            "Status",
            "Jumlah"
        ]

        fig_status = px.pie(
            status_count,
            names="Status",
            values="Jumlah",
            title="Proporsi Status Cabang"
        )

        st.plotly_chart(
            fig_status,
            use_container_width=True
        )
        
        # PIE KATEGORI LOKASI

        fig_kategori = px.pie(
            df,
            names="Kategori_Lokasi",
            title="Distribusi Kategori Lokasi"
        )

        st.plotly_chart(
            fig_kategori,
            use_container_width=True
        )

        # SCATTER TRAFFIC VS PROFIT

        fig_scatter = px.scatter(
            df,
            x="Traffic_Harian",
            y="Profit_Bulanan",
            color="Status_Cabang",
            title="Traffic Harian vs Profit Bulanan"
        )

        st.plotly_chart(
            fig_scatter,
            use_container_width=True
        )

# ==================================================
# DATASET MANAGER
# ==================================================

elif menu == "Dataset Manager":

    st.header("📁 Dataset Manager")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🎲 Generate Dataset"):

            df = generate_dataset()

            st.session_state["dataset"] = df

            st.success(
                "Dataset berhasil dibuat!"
            )

    with col2:

        uploaded_file = st.file_uploader(
            "Upload CSV atau XLSX",
            type=["csv", "xlsx"]
        )

        if uploaded_file is not None:

            if uploaded_file.name.endswith(".csv"):

                df = pd.read_csv(
                    uploaded_file
                )

            else:

                df = pd.read_excel(
                    uploaded_file
                )

            st.subheader(
                "🧠 Smart Column Mapping"
            )

            required_columns = {

                "Lokasi":
                [
                    "lokasi",
                    "location",
                    "area",
                    "city"
                ],

                "Kepadatan_Penduduk":
                [
                    "population",
                    "populasi",
                    "kepadatan"
                ],

                "Traffic_Harian":
                [
                    "traffic",
                    "visitor",
                    "pengunjung",
                    "votes"
                ],

                "Jumlah_Kompetitor":
                [
                    "competitor",
                    "kompetitor"
                ],

                "Harga_Sewa":
                [
                    "rent",
                    "sewa"
                ],

                "Daya_Beli":
                [
                    "income",
                    "daya beli",
                    "average cost"
                ],

                "Profit_Bulanan":
                [
                    "profit",
                    "revenue",
                    "sales"
                ],

                "Status_Cabang":
                [
                    "status",
                    "success"
                ]
            }

            mapping = {}

            for target_col, keywords in required_columns.items():

                detected = None

                for col in df.columns:

                    if any(
                        keyword in col.lower()
                        for keyword in keywords
                    ):

                        detected = col
                        break

                if detected is None:

                    detected = df.columns[0]

                default_index = list(
                    df.columns
                ).index(
                    detected
                )

                mapping[target_col] = st.selectbox(
                    target_col,
                    options=df.columns,
                    index=default_index,
                    key=f"map_{target_col}"
                )

            if st.button(
                "✅ Gunakan Dataset"
            ):

                df_final = df.rename(
                    columns={
                        v: k
                        for k, v in mapping.items()
                    }
                )

                st.session_state[
                    "dataset"
                ] = df_final

                st.success(
                    "Dataset berhasil digunakan!"
                )

                st.dataframe(
                    df_final.head(),
                    use_container_width=True
                )

    if "dataset" in st.session_state:

        st.subheader(
            "Preview Dataset"
        )

        st.dataframe(
            st.session_state["dataset"],
            use_container_width=True
        )

# ==================================================
# MENU LAINNYA
# ==================================================

elif menu == "Certainty":

    st.header("🎯 Certainty Analysis (SAW)")

    if "dataset" not in st.session_state:

        st.warning(
            "Silakan generate atau upload dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        st.subheader("Pengaturan Bobot Kriteria")

        col1, col2 = st.columns(2)

        with col1:

            w_kepadatan = st.slider(
                "Kepadatan Penduduk",
                0.0,
                1.0,
                0.25,
                0.05
            )

            w_traffic = st.slider(
                "Traffic Harian",
                0.0,
                1.0,
                0.30,
                0.05
            )

            w_kompetitor = st.slider(
                "Jumlah Kompetitor",
                0.0,
                1.0,
                0.15,
                0.05
            )

        with col2:

            w_sewa = st.slider(
                "Harga Sewa",
                0.0,
                1.0,
                0.10,
                0.05
            )

            w_daya_beli = st.slider(
                "Daya Beli",
                0.0,
                1.0,
                0.20,
                0.05
            )

        total_bobot = (
            w_kepadatan
            + w_traffic
            + w_kompetitor
            + w_sewa
            + w_daya_beli
        )

        st.info(
            f"Total Bobot = {round(total_bobot,2)}"
        )

        if abs(total_bobot - 1.0) > 0.01:

            st.error(
                "Total bobot harus = 1.00"
            )

        else:

            weights = {

                "kepadatan": w_kepadatan,

                "traffic": w_traffic,

                "kompetitor": w_kompetitor,

                "sewa": w_sewa,

                "daya_beli": w_daya_beli
            }

            result = calculate_saw(
                df,
                weights
            )

            st.subheader(
                "🏆 Top 10 Lokasi Terbaik"
            )

            st.dataframe(
                result[
                    [
                        "Ranking",
                        "Lokasi",
                        "SAW_Score"
                    ]
                ].head(10),
                use_container_width=True
            )

            st.subheader(
                "📈 Visualisasi Ranking"
            )

            top10 = result.head(10)

            fig_rank = px.bar(
                top10,
                x="Lokasi",
                y="SAW_Score",
                title="Top 10 Lokasi Terbaik"
            )

            st.plotly_chart(
                fig_rank,
                use_container_width=True
            )

            st.subheader(
                "📋 Hasil Lengkap"
            )

            st.dataframe(
                result,
                use_container_width=True
            )

elif menu == "Risk":

    st.header("⚠️ Risk Analysis (EMV)")

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        result = calculate_risk(df)

        st.subheader(
            "Top 10 Lokasi Berdasarkan EMV"
        )

        st.dataframe(
            result[
                [
                    "Risk_Ranking",
                    "Lokasi",
                    "EMV"
                ]
            ].head(10),
            use_container_width=True
        )

        fig = px.bar(
            result.head(10),
            x="Lokasi",
            y="EMV",
            title="Top 10 EMV"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Hasil Lengkap"
        )

        st.dataframe(
            result,
            use_container_width=True
        )

elif menu == "Uncertainty":

    st.header("❓ Uncertainty Analysis")

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        result = calculate_uncertainty(df)

        metode = st.selectbox(
            "Pilih Metode",
            [
                "Maximax",
                "Maximin",
                "Laplace",
                "Minimax_Regret"
            ]
        )

        if metode == "Minimax_Regret":

            ranking = result.sort_values(
                by=metode,
                ascending=True
            )

        else:

            ranking = result.sort_values(
                by=metode,
                ascending=False
            )

        st.subheader(
            f"Top 10 Lokasi ({metode})"
        )

        st.dataframe(
            ranking[
                [
                    "Lokasi",
                    metode
                ]
            ].head(10),
            use_container_width=True
        )

        fig = px.bar(
            ranking.head(10),
            x="Lokasi",
            y=metode,
            title=f"Top 10 {metode}"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

elif menu == "Probability":

    st.header(
        "🎲 Probability Analysis"
    )

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        result = calculate_probability(df)

        st.subheader(
            "Top 10 Probabilitas Keberhasilan"
        )

        ranking = result.sort_values(
            by="Prob_Sukses",
            ascending=False
        )

        st.dataframe(
            ranking[
                [
                    "Lokasi",
                    "Prob_Sukses",
                    "Risk_Level"
                ]
            ].head(10),
            use_container_width=True
        )

        fig = px.bar(
            ranking.head(10),
            x="Lokasi",
            y="Prob_Sukses",
            color="Risk_Level",
            title="Probabilitas Keberhasilan"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Distribusi Risk Level"
        )

        risk_count = (
            result["Risk_Level"]
            .value_counts()
            .reset_index()
        )

        risk_count.columns = [
            "Risk_Level",
            "Jumlah"
        ]

        fig2 = px.pie(
            risk_count,
            names="Risk_Level",
            values="Jumlah",
            title="Distribusi Risiko"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

elif menu == "Utility":

    st.header(
        "💎 Utility Analysis"
    )

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        result = calculate_utility(df)

        ranking = result.sort_values(
            by="Utility_Score",
            ascending=False
        )

        st.subheader(
            "Top 10 Utility Score"
        )

        st.dataframe(
            ranking[
                [
                    "Lokasi",
                    "Profit_Bulanan",
                    "Utility_Score"
                ]
            ].head(10),
            use_container_width=True
        )

        fig = px.bar(
            ranking.head(10),
            x="Lokasi",
            y="Utility_Score",
            title="Top Utility Score"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Distribusi Utility"
        )

        fig2 = px.histogram(
            ranking,
            x="Utility_Score",
            nbins=20
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

elif menu == "Simulation":

    st.header(
        "🎲 Monte Carlo Simulation"
    )

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        jumlah_simulasi = st.slider(
            "Jumlah Simulasi",
            100,
            5000,
            1000,
            100
        )

        simulation_result = (
            monte_carlo_simulation(
                df,
                jumlah_simulasi
            )
        )

        avg_profit = (
            simulation_result[
                "Simulated_Profit"
            ].mean()
        )

        min_profit = (
            simulation_result[
                "Simulated_Profit"
            ].min()
        )

        max_profit = (
            simulation_result[
                "Simulated_Profit"
            ].max()
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Average Profit",
            round(avg_profit, 2)
        )

        c2.metric(
            "Minimum Profit",
            round(min_profit, 2)
        )

        c3.metric(
            "Maximum Profit",
            round(max_profit, 2)
        )

        fig = px.histogram(
            simulation_result,
            x="Simulated_Profit",
            nbins=30,
            title="Monte Carlo Profit Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Sample Simulation Result"
        )

        st.dataframe(
            simulation_result.head(20),
            use_container_width=True
        )

elif menu == "What If Analysis":

    st.header(
        "📈 What If Analysis"
    )

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        traffic_change = st.slider(
            "Perubahan Traffic (%)",
            -50,
            50,
            0
        )

        rent_change = st.slider(
            "Perubahan Harga Sewa (%)",
            -50,
            50,
            0
        )

        from modules.whatif import apply_scenario

        # ==========================
        # HASIL AWAL
        # ==========================

        baseline = calculate_dss(df)

        # ==========================
        # HASIL SETELAH SKENARIO
        # ==========================

        scenario_df = apply_scenario(
            df,
            traffic_change,
            rent_change
        )

        result = calculate_dss(
            scenario_df
        )

        # ==========================
        # LOKASI TERBAIK AWAL
        # ==========================

        lokasi_awal = baseline.iloc[0]["Lokasi"]

        score_awal = baseline.iloc[0]["DSS_Score"]

        rank_awal = baseline[
            baseline["Lokasi"] == lokasi_awal
        ]["Final_Ranking"].values[0]

        rank_baru = result[
            result["Lokasi"] == lokasi_awal
        ]["Final_Ranking"].values[0]

        score_baru = result[
            result["Lokasi"] == lokasi_awal
        ]["DSS_Score"].values[0]

        # ==========================
        # KPI
        # ==========================

        st.subheader(
            "📊 Dampak Skenario"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Lokasi Terbaik Awal",
            lokasi_awal
        )

        c2.metric(
            "Ranking",
            rank_baru,
            rank_baru - rank_awal
        )

        c3.metric(
            "DSS Score",
            round(score_baru, 2),
            round(score_baru - score_awal, 2)
        )

        st.divider()

        # ==========================
        # TOP 10 SESUDAH SKENARIO
        # ==========================

        st.subheader(
            "🏆 Top 10 Setelah Skenario"
        )

        st.dataframe(
            result[
                [
                    "Final_Ranking",
                    "Lokasi",
                    "DSS_Score",
                    "Recommendation"
                ]
            ].head(10),
            use_container_width=True
        )

        fig = px.bar(
            result.head(10),
            x="Lokasi",
            y="DSS_Score",
            color="Recommendation",
            title="Top 10 Setelah Skenario"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ==========================
        # PERUBAHAN RANKING
        # ==========================

        compare = baseline[
            ["Lokasi", "Final_Ranking"]
        ].merge(
            result[
                ["Lokasi", "Final_Ranking"]
            ],
            on="Lokasi",
            suffixes=(
                "_Awal",
                "_Baru"
            )
        )

        compare["Perubahan"] = (
            compare["Final_Ranking_Awal"]
            -
            compare["Final_Ranking_Baru"]
        )

        st.subheader(
            "🚀 Top 10 Lokasi Paling Naik"
        )

        st.dataframe(
            compare.sort_values(
                by="Perubahan",
                ascending=False
            ).head(10),
            use_container_width=True
        )

elif menu == "DSS Recommendation":

    st.header(
        "🏆 DSS Recommendation Engine"
    )

    if "dataset" not in st.session_state:

        st.warning(
            "Generate dataset terlebih dahulu."
        )

    else:

        df = st.session_state["dataset"]

        result = calculate_dss(df)

        best = result.iloc[0]

        st.success(
            f"Lokasi Terbaik : {best['Lokasi']}"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "DSS Score",
            round(
                best["DSS_Score"],
                2
            )
        )

        c2.metric(
            "Profit",
            round(
                best["Profit_Bulanan"],
                2
            )
        )

        c3.metric(
            "Status",
            best["Recommendation"]
        )

        st.divider()

        st.subheader(
            "Top 10 Recommendation"
        )

        st.dataframe(

            result[
                [
                    "Final_Ranking",
                    "Lokasi",
                    "DSS_Score",
                    "Recommendation"
                ]
            ].head(10),

            use_container_width=True

        )

        fig = px.bar(

            result.head(10),

            x="Lokasi",

            y="DSS_Score",

            color="Recommendation",

            title="Top 10 DSS Recommendation"

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            "Full Result"
        )

        st.dataframe(
            result,
            use_container_width=True
        )

        st.divider()

        if st.button(
            "📊 Export Excel Report"
        ):

            excel_file = generate_excel_report(
                df,
                result
            )

            with open(
                excel_file,
                "rb"
            ) as file:

                st.download_button(

                    label="⬇ Download Excel",

                    data=file,

                    file_name=excel_file,

                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

                )
