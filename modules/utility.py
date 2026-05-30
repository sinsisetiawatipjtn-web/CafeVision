import pandas as pd

def calculate_utility(df):

    result = df.copy()

    min_profit = result["Profit_Bulanan"].min()
    max_profit = result["Profit_Bulanan"].max()

    result["Utility_Score"] = (

        result["Profit_Bulanan"]
        - min_profit

    ) / (

        max_profit
        - min_profit

    )

    result["Utility_Score"] = (
        result["Utility_Score"] * 100
    )

    return result