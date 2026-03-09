import torch

file_path = "/Users/esangyam/Desktop/Code/mutag-gnn/experiments/best_model.pt"

# Load the data
data = torch.load(file_path, map_location=torch.device('cpu')) # Use 'cpu' if you don't have a GPU

# Print the keys if it's a dictionary (common for saved models)
if isinstance(data, dict):
    print("Keys in the loaded data:", data.keys())
    # You can then access specific items, e.g., print(data['model_state_dict'].keys())

# Print the entire structure or specific parameters
print(data)
