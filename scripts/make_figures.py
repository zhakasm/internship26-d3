import argparse
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()

parser.add_argument(
    "--input", default="results/ablation_summary.csv"
)

parser.add_argument(
    "--output", default="figures"
)

args = parser.parse_args()

df = pd.read_csv(args.input)

output = Path(args.output)
output.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 11,
    "figure.dpi": 150
})

metrics = {
    "PSNR": "PSNR (dB)",
    "SSIM": "SSIM",
    "CPU_time_ms": "CPU latency (ms)",
    "parameters": "Number of parameters"
}

models = [
    "ESPCN_Standard",
    "ESPCN_Compact"
]

colors = ["#345995", "#159D91"]

labels = [
    "Set5 x2",
    "Set5 x4",
    "Set14 x2",
    "Set14 x4"
]

conditions = [
    ("Set5", 2),
    ("Set5", 4),
    ("Set14", 2),
    ("Set14", 4)
]

for metric, ylabel in metrics.items():

    fig, ax = plt.subplots(figsize=(9, 5))

    x = np.arange(len(conditions))
    width = 0.34

    for i, model in enumerate(models):

        means, stds = [], []

        for dataset, scale in conditions:

            row = df[
                (df["model"] == model) &
                (df["dataset"] == dataset) &
                (df["scale"] == scale) &
                (df["metric"] == metric)
            ].iloc[0]

            means.append(row["mean"])
            stds.append(row["std"])

        ax.bar(
            x + (i - 0.5) * width,
            means,
            width,
            yerr=stds,
            capsize=4,
            color=colors[i],
            label=model.replace("_", " ")
        )

    ax.set_xticks(x)
    ax.set_xticklabels(labels)

    ax.set_ylabel(ylabel)
    ax.set_title(f"ESPCN Ablation: {ylabel}")
    ax.legend()
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    fig.text(
        0.5, 0.01,
        "Mean ± standard deviation across 5 seeds",
        ha="center",
        fontsize=10
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    for ext in ["png", "pdf"]:

        fig.savefig(
            output / f"ablation_{metric}.{ext}",
            dpi=300,
            bbox_inches="tight"
        )

    plt.close(fig)

    print(f"Saved: ablation_{metric}")

print("All figures generated successfully!")
