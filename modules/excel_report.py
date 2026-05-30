import pandas as pd

from modules.certainty import calculate_saw
from modules.risk import calculate_risk
from modules.uncertainty import calculate_uncertainty
from modules.probability import calculate_probability
from modules.utility import calculate_utility


def generate_excel_report(
    df,
    dss_result,
    filename="CafeVision_Report.xlsx"
):

    weights = {
        "kepadatan":0.25,
        "traffic":0.30,
        "kompetitor":0.15,
        "sewa":0.10,
        "daya_beli":0.20
    }

    saw = calculate_saw(
        df,
        weights
    )

    risk = calculate_risk(df)

    unc = calculate_uncertainty(df)

    prob = calculate_probability(df)

    util = calculate_utility(df)

    summary = pd.DataFrame({

        "Item":[
            "Total Lokasi",
            "Rata-rata Profit",
            "Cabang Berhasil",
            "Cabang Gagal",
            "Best DSS Location"
        ],

        "Value":[

            len(df),

            round(
                df["Profit_Bulanan"].mean(),
                2
            ),

            (
                df["Status_Cabang"]
                ==
                "Berhasil"
            ).sum(),

            (
                df["Status_Cabang"]
                ==
                "Gagal"
            ).sum(),

            dss_result.iloc[0]["Lokasi"]

        ]

    })

    with pd.ExcelWriter(
        filename,
        engine="openpyxl"
    ) as writer:

        summary.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

        saw.to_excel(
            writer,
            sheet_name="Certainty",
            index=False
        )

        risk.to_excel(
            writer,
            sheet_name="Risk",
            index=False
        )

        unc.to_excel(
            writer,
            sheet_name="Uncertainty",
            index=False
        )

        prob.to_excel(
            writer,
            sheet_name="Probability",
            index=False
        )

        util.to_excel(
            writer,
            sheet_name="Utility",
            index=False
        )

        dss_result.to_excel(
            writer,
            sheet_name="DSS",
            index=False
        )

    return filename