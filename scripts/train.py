
import torch
import yaml
import argparse

from src.dataset.hf_loader import load_mutag_from_hf
from src.training.cross_validate import cross_validate
from src.utils.seed import set_seed
from src.utils.tracker import update_best_result
from src.utils.logger import log_experiment


def main():

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=str, required=True)

    args = parser.parse_args()

    with open(args.config) as f:
        config = yaml.safe_load(f)

    set_seed(config["seed"])

    device = torch.device(
        "mps" if torch.backends.mps.is_available() else "cpu"
    )

    print("Using device:", device)

    data_list, in_channels, num_classes = load_mutag_from_hf()

    mean_acc, std_acc = cross_validate(
        data_list=data_list,
        config=config,
        in_channels=in_channels,
        num_classes=num_classes,
        device=device
    )

    print(f"Accuracy: {mean_acc:.4f} ± {std_acc:.4f}")

    log_experiment(config, mean_acc, std_acc)

    update_best_result(mean_acc, std_acc, config)


if __name__ == "__main__":
    main()