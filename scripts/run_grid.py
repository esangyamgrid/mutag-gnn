import subprocess
import itertools
import yaml
import os

models = ["gat"]
poolings = ["max"]
hidden_dims = [128]
lrs = [0.001,0.005]
heads= [4]
base_config_path = "configs/base.yaml"

with open(base_config_path) as f:
    base_config = yaml.safe_load(f)

exp_id = 0

for model, pooling, hidden_dim, lr in itertools.product(
    models, poolings, hidden_dims, lrs
):

    config = base_config.copy()

    config["model"] = model
    config["pooling"] = pooling
    config["hidden_dim"] = hidden_dim
    config["lr"] = lr
    print("Generated config:", config)

    config_path = f"configs/generated/exp_{exp_id}.yaml"

    with open(config_path, "w") as f:
        yaml.dump(config, f)

    print(f"Running EXP {exp_id}: {model}, {pooling}, {hidden_dim}, {lr}")

    subprocess.run([
        "python",
        "-m",
        "scripts.train",
        "--config",
        config_path
    ])

    exp_id += 1