import pandas as pd

def calculate_probability(df):

    result = df.copy()

    max_profit = result["Profit_Bulanan"].max()

    result["Prob_Sukses"] = (
        result["Profit_Bulanan"]
        / max_profit
    )

    result["Prob_Sukses"] = (
        result["Prob_Sukses"] * 100
    )

    def kategori(x):

        if x >= 80:
            return "Tinggi"

        elif x >= 60:
            return "Sedang"

        else:
            return "Rendah"

    result["Risk_Level"] = (
        result["Prob_Sukses"]
        .apply(kategori)
    )

    return result