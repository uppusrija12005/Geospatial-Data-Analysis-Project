import pandas as pd

df = pd.read_csv("sales_data.csv")

print("Sales Data")
print(df)

# Demand per store
df["DemandPerStore"] = df["Sales"] / df["Stores"]

print("\nDemand Per Store")
print(df[["Region", "DemandPerStore"]])

best_region = df.loc[df["DemandPerStore"].idxmax()]

print("\nBest Expansion Region:")
print(best_region["Region"])

with open("analysis_report.txt", "w") as f:
    f.write("GEOSPATIAL DATA ANALYSIS REPORT\n\n")
    f.write("Demand Per Store by Region:\n")
    f.write(df[["Region","DemandPerStore"]].to_string(index=False))
    f.write("\n\nRecommended Expansion Region:\n")
    f.write(best_region["Region"])

print("\nReport Generated Successfully")