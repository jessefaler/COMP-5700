from datasets import load_dataset
import pandas as pd

# Load the dataset with the all_repository configuration
dataset = load_dataset("hao-li/AIDev", "all_repository")

# Access the train split
repositories = dataset["train"]

# Extract data and create DataFrame
data = []
for item in repositories:
    data.append({
        "REPOID": item.get("id", ""),
        "LANG": item.get("language", ""),
        "STARS": item.get("stars", ""),
        "REPOURL": item.get("url", "")
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("task2_output.csv", index=False)
print("Task-2 completed. Output saved to task2_output.csv")

