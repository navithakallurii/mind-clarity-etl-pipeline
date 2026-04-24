import pandas as pd

# Step 1: Extract (raw mental state data)
data = {
    "name": ["Navitha", "Nancy", "Naina", None],
    "state": ["confused", "focused", "distracted", "confused"]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Step 2: Transform (clean data)
df = df.dropna()

# Step 3: Clarity mapping logic
def map_clarity(state):
    if state == "focused":
        return "High Clarity"
    elif state == "confused":
        return "Low Clarity"
    else:
        return "Medium Clarity"

# Step 4: Confidence scoring
def confidence_score(state):
    if state == "focused":
        return 90
    elif state == "confused":
        return 40
    else:
        return 65

df["clarity_level"] = df["state"].apply(map_clarity)
df["confidence_score"] = df["state"].apply(confidence_score)

print("\nProcessed Data:")
print(df)

# Step 5: Load (save output)
df.to_csv("mind_clarity_output.csv", index=False)

print("\nFinal Output Saved!")
