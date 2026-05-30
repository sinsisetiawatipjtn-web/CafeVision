import pandas as pd

def calculate_saw(df, weights):

    result = df.copy()

    # BENEFIT
    result["N_Kepadatan"] = (
        result["Kepadatan_Penduduk"]
        / result["Kepadatan_Penduduk"].max()
    )

    result["N_Traffic"] = (
        result["Traffic_Harian"]
        / result["Traffic_Harian"].max()
    )

    result["N_DayaBeli"] = (
        result["Daya_Beli"]
        / result["Daya_Beli"].max()
    )

    # COST
    result["N_Kompetitor"] = (
        result["Jumlah_Kompetitor"].min()
        / result["Jumlah_Kompetitor"]
    )

    result["N_Sewa"] = (
        result["Harga_Sewa"].min()
        / result["Harga_Sewa"]
    )

    result["SAW_Score"] = (

        result["N_Kepadatan"]
        * weights["kepadatan"]

        +

        result["N_Traffic"]
        * weights["traffic"]

        +

        result["N_Kompetitor"]
        * weights["kompetitor"]

        +

        result["N_Sewa"]
        * weights["sewa"]

        +

        result["N_DayaBeli"]
        * weights["daya_beli"]

    )

    result = result.sort_values(
        by="SAW_Score",
        ascending=False
    )

    result["Ranking"] = range(
        1,
        len(result) + 1
    )

    return result