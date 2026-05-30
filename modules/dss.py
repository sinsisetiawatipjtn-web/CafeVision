import pandas as pd

from modules.certainty import calculate_saw
from modules.risk import calculate_risk
from modules.uncertainty import calculate_uncertainty
from modules.probability import calculate_probability
from modules.utility import calculate_utility


def normalize(series):

    return (
        (series - series.min())
        /
        (series.max() - series.min())
    )


def calculate_dss(df):

    weights = {

        "kepadatan": 0.25,
        "traffic": 0.30,
        "kompetitor": 0.15,
        "sewa": 0.10,
        "daya_beli": 0.20

    }

    saw = calculate_saw(
        df,
        weights
    )

    risk = calculate_risk(df)

    uncertainty = calculate_uncertainty(df)

    probability = calculate_probability(df)

    utility = calculate_utility(df)

    result = df.copy()

    result["SAW"] = saw["SAW_Score"]

    result["EMV"] = risk["EMV"]

    result["Laplace"] = uncertainty["Laplace"]

    result["Probability"] = probability["Prob_Sukses"]

    result["Utility"] = utility["Utility_Score"]

    result["SAW_N"] = normalize(
        result["SAW"]
    )

    result["EMV_N"] = normalize(
        result["EMV"]
    )

    result["Laplace_N"] = normalize(
        result["Laplace"]
    )

    result["Probability_N"] = normalize(
        result["Probability"]
    )

    result["Utility_N"] = normalize(
        result["Utility"]
    )

    result["DSS_Score"] = (

        0.25 * result["SAW_N"]

        +

        0.20 * result["EMV_N"]

        +

        0.15 * result["Laplace_N"]

        +

        0.20 * result["Probability_N"]

        +

        0.20 * result["Utility_N"]

    ) * 100

    def kategori(x):

        if x >= 85:
            return "Recommended"

        elif x >= 70:
            return "Consider"

        else:
            return "Not Recommended"

    result["Recommendation"] = (
        result["DSS_Score"]
        .apply(kategori)
    )

    result = result.sort_values(
        by="DSS_Score",
        ascending=False
    )

    result["Final_Ranking"] = (
        range(
            1,
            len(result) + 1
        )
    )

    return result