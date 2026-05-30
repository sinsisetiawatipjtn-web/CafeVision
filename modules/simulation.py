import pandas as pd
import numpy as np

def monte_carlo_simulation(df, n_simulations=1000):

    mean_profit = df["Profit_Bulanan"].mean()

    std_profit = df["Profit_Bulanan"].std()

    simulations = np.random.normal(
        mean_profit,
        std_profit,
        n_simulations
    )

    result = pd.DataFrame(
        {
            "Simulated_Profit": simulations
        }
    )

    return result