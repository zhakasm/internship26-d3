# D3 — Small CNN Super-Resolution: SRCNN vs ESPCN

## Research question
How do model size and upscale factor affect PSNR/SSIM and CPU inference speed in small super-resolution CNNs?

## Planned experiments
Implement SRCNN and ESPCN, train on a DIV2K subset and evaluate on Set5 and Set14. Report PSNR, SSIM, parameter count and CPU milliseconds per image.

## Environment setup
Clone the private repository using an authorized GitHub account, then run:

```bash
conda env create -f environment.yml
conda activate d3-super-resolution
jupyter lab
```

Open `notebooks/00_hello_world.ipynb` and run all cells. Alternatively, open the notebook in Google Colab and run all cells using its preinstalled libraries; record the actual versions printed by the notebook. GPU availability depends on the runtime.

## Status
Initial setup. Training and benchmark results are not yet available. Dataset splits, experiment settings and licensing will be documented before experiments.
