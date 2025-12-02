from datasets import load_dataset
import pandas as pd
import re

# Load the dataset with the pr_commit_details configuration
dataset = load_dataset("hao-li/AIDev", "pr_commit_details")

# Access the train split
commit_details = dataset["train"]

# Function to remove special characters from diff
def clean_diff(patch):
    if patch is None:
        return ""
    # Remove special characters that might cause encoding errors
    # Keep alphanumeric, spaces, and common diff characters
    cleaned = re.sub(r'[^\w\s\-\+\@\#\*\.\/\\]', '', str(patch))
    return cleaned

# Extract data and create DataFrame
data = []
for item in commit_details:
    data.append({
        "PRID": item.get("pr_id", ""),
        "PRSHA": item.get("sha", ""),
        "PRCOMMITMESSAGE": item.get("message", ""),
        "PRFILE": item.get("filename", ""),
        "PRSTATUS": item.get("status", ""),
        "PRADDS": item.get("additions", ""),
        "PRDELSS": item.get("deletions", ""),
        "PRCHANGECOUNT": item.get("changes", ""),
        "PRDIFF": clean_diff(item.get("patch", ""))
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("task4_output.csv", index=False)
print("Task-4 completed. Output saved to task4_output.csv")

