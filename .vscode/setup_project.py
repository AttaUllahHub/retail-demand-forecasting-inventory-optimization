
import os

folders = [
    "data/raw",
    "data/processed",
    "notebooks",
    "src",
    "models",
    "reports/figures",
    "dashboard"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

print("All project folders created successfully!")

