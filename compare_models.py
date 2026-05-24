import pandas as pd

lr = pd.read_csv("/root/logistic_regression_results.csv")
dt = pd.read_csv("/root/decision_tree_results.csv")
rf = pd.read_csv("/root/random_forest_results.csv")

comparison = pd.concat([lr, dt, rf], ignore_index=True)

print("\nAlgorithm Comparison Table\n")
print(comparison)

comparison.to_csv("/root/final_algorithm_comparison.csv", index=False)

print("Final comparison saved to /root/final_algorithm_comparison.csv")
