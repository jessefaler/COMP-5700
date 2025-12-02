from datasets import load_dataset
import pandas as pd
import re

# Security keywords from References
security_keywords = [
    "race", "racy", "buffer", "overflow", "stack", "integer", "signedness",
    "underflow", "improper", "unauthenticated", "gain access", "permission",
    "cross site", "css", "xss", "denial service", "dos", "crash", "deadlock",
    "injection", "request forgery", "csrf", "xsrf", "forged", "security",
    "vulnerability", "vulnerable", "exploit", "attack", "bypass", "backdoor",
    "threat", "expose", "breach", "violate", "fatal", "blacklist", "overrun",
    "insecure"
]

# Function to check if text contains security keywords
def has_security_keyword(text):
    if text is None:
        return 0
    text_lower = str(text).lower()
    for keyword in security_keywords:
        if keyword.lower() in text_lower:
            return 1
    return 0

# Load data from previous tasks
pull_requests_dataset = load_dataset("hao-li/AIDev", "all_pull_request")
task_types_dataset = load_dataset("hao-li/AIDev", "pr_task_type")

pull_requests = pull_requests_dataset["train"]
task_types = task_types_dataset["train"]

# Create dictionaries for quick lookup
pr_dict = {}
for item in pull_requests:
    pr_dict[item.get("id", "")] = {
        "agent": item.get("agent", ""),
        "title": item.get("title", ""),
        "body": item.get("body", "")
    }

task_type_dict = {}
for item in task_types:
    task_type_dict[item.get("id", "")] = {
        "type": item.get("type", ""),
        "confidence": item.get("confidence", "")
    }

# Combine data
data = []
for pr_id in pr_dict:
    pr_info = pr_dict[pr_id]
    task_info = task_type_dict.get(pr_id, {"type": "", "confidence": ""})
    
    # Check security keywords in title and body
    title_has_security = has_security_keyword(pr_info["title"])
    body_has_security = has_security_keyword(pr_info["body"])
    security_flag = 1 if (title_has_security or body_has_security) else 0
    
    data.append({
        "ID": pr_id,
        "AGENT": pr_info["agent"],
        "TYPE": task_info["type"],
        "CONFIDENCE": task_info["confidence"],
        "SECURITY": security_flag
    })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("task5_output.csv", index=False)
print("Task-5 completed. Output saved to task5_output.csv")

