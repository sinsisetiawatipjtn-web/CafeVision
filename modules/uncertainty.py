import pandas as pd

def calculate_uncertainty(df):

    result = df.copy()

    result["Optimis"] = (
        result["Profit_Bulanan"] * 1.3
    )

    result["Pesimis"] = (
        result["Profit_Bulanan"] * 0.5
    )

    # MAXIMAX

    result["Maximax"] = result[
        ["Optimis", "Pesimis"]
    ].max(axis=1)

    # MAXIMIN

    result["Maximin"] = result[
        ["Optimis", "Pesimis"]
    ].min(axis=1)

    # LAPLACE

    result["Laplace"] = (
        result["Optimis"]
        +
        result["Pesimis"]
    ) / 2

    # MINIMAX REGRET

    best_optimis = result["Optimis"].max()
    best_pesimis = result["Pesimis"].max()

    regret_optimis = (
        best_optimis
        - result["Optimis"]
    )

    regret_pesimis = (
        best_pesimis
        - result["Pesimis"]
    )

    result["Minimax_Regret"] = pd.concat(
        [
            regret_optimis,
            regret_pesimis
        ],
        axis=1
    ).max(axis=1)

    return result