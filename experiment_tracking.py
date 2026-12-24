
import json
import os
from datetime import datetime

RESULTS_FILE = "outputs/experiment_results.json"
MODEL_FILE = "models/best_model.pkl"
REGISTRY_FILE = "models/model_registry.json"

with open(RESULTS_FILE, "r") as file:
    experiment_data = json.load(file)

registry_entry = {
    "model_name": experiment_data["best_model"],
    "model_file": MODEL_FILE,
    "test_mae": experiment_data["test_mae"],
    "test_rmse": experiment_data["test_rmse"],
    "best_parameters": experiment_data["best_parameters"],
    "best_cv_rmse": experiment_data["best_cv_rmse"],
    "registered_at": datetime.now().isoformat(),
    "status": "Registered"
}

if os.path.exists(REGISTRY_FILE):
    with open(REGISTRY_FILE, "r") as file:
        registry = json.load(file)
else:
    registry = []

registry.append(registry_entry)

with open(REGISTRY_FILE, "w") as file:
    json.dump(registry, file, indent=4)

print("Tuned model registered successfully!")
print(json.dumps(registry_entry, indent=4))
