import pandas as pd

def calculate_risk(df):

    result = df.copy()

    result["Prob_Sukses"] = 0.7
    result["Prob_Gagal"] = 0.3

    result["Profit_Sukses"] = (
        result["Profit_Bulanan"]
    )

    result["Profit_Gagal"] = (
        result["Profit_Bulanan"] * 0.4
    )

    result["EMV"] = (

        result["Prob_Sukses"]
        *
        result["Profit_Sukses"]

        +

        result["Prob_Gagal"]
        *
        result["Profit_Gagal"]

    )

    result = result.sort_values(
        by="EMV",
        ascending=False
    )

    result["Risk_Ranking"] = range(
        1,
        len(result) + 1
    )

    return result