from datasets import load_dataset
import pandas as pd

# Load the dataset with the all_pull_request configuration
dataset = load_dataset("hao-li/AIDev", "all_pull_request")

# Access the train split
pull_requests = dataset["train"]

# Extract data and create DataFrame
data = []
for item in pull_requests:
    data.append({
        "TITLE": item.get("title", ""),
        "ID": item.get("id", ""),
        "AGENTNAME": item.get("agent", ""),
        "BODYSTRING": item.get("body", ""),
        "REPOID": item.get("repo_id", ""),
        "REPOURL": item.get("repo_url", "")
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("task1_output.csv", index=False)
print("Task-1 completed. Output saved to task1_output.csv")

