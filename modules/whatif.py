import pandas as pd
import numpy as np

def apply_scenario(
    df,
    traffic_change=0,
    rent_change=0
):

    scenario = df.copy()

    # ==========================
    # UBAH TRAFFIC
    # ==========================

    scenario["Traffic_Harian"] = (
        scenario["Traffic_Harian"]
        *
        (1 + traffic_change / 100)
    )

    # ==========================
    # UBAH SEWA
    # ==========================

    scenario["Harga_Sewa"] = (
        scenario["Harga_Sewa"]
        *
        (1 + rent_change / 100)
    )

    # ==========================
    # HITUNG ULANG PROFIT
    # ==========================

    scenario["Profit_Bulanan"] = (

        (scenario["Traffic_Harian"] * 0.006)

        +

        (scenario["Daya_Beli"] * 12)

        +

        (scenario["Kepadatan_Penduduk"] * 0.002)

        -

        (scenario["Jumlah_Kompetitor"] * 3)

        -

        (scenario["Harga_Sewa"] * 2)

    )

    scenario["Profit_Bulanan"] = (
        scenario["Profit_Bulanan"]
        .round(2)
    )

    scenario["Status_Cabang"] = np.where(
        scenario["Profit_Bulanan"] > 60,
        "Berhasil",
        "Gagal"
    )

    return scenario
