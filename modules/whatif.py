import pandas as pd

def apply_scenario(
    df,
    traffic_change=0,
    rent_change=0
):

    scenario = df.copy()

    scenario["Traffic_Harian"] = (
        scenario["Traffic_Harian"]
        *
        (1 + traffic_change/100)
    )

    scenario["Harga_Sewa"] = (
        scenario["Harga_Sewa"]
        *
        (1 + rent_change/100)
    )

    return scenario