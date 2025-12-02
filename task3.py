from datasets import load_dataset
import pandas as pd

# Load the dataset with the pr_task_type configuration
dataset = load_dataset("hao-li/AIDev", "pr_task_type")

# Access the train split
task_types = dataset["train"]

# Extract data and create DataFrame
data = []
for item in task_types:
    data.append({
        "PRID": item.get("id", ""),
        "PRTITLE": item.get("title", ""),
        "PRREASON": item.get("reason", ""),
        "PRTYPE": item.get("type", ""),
        "CONFIDENCE": item.get("confidence", "")
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("task3_output.csv", index=False)
print("Task-3 completed. Output saved to task3_output.csv")

