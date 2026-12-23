# Week 3 - Ablation and Robustness Plan

Task ID: D3
Intern ID: I18

## Research Question

How does reducing the number of feature channels
in ESPCN affect reconstruction quality, model size
and CPU inference time?

## Hypothesis

Reducing the number of feature channels will decrease
the parameter count and CPU inference time, with a
possible reduction in PSNR and SSIM.

## Experimental Variants

- ESPCN Standard: 64 and 32 feature channels.
- ESPCN Compact: 32 and 16 feature channels.

## Experimental Settings

- Training dataset: DIV2K subset (100 images).
- Test datasets: Set5 and Set14.
- Upscaling factors: x2 and x4.
- Random seeds: 42, 43, 44, 45, 46.
- Epochs: 10.
- Optimizer: Adam.
- Learning rate: 0.001.
- Batch size: 64.
- Loss function: MSE.
- Use identical training patches and evaluation
  settings for both variants.

## Evaluation Metrics

- PSNR
- SSIM
- CPU inference time (ms)
- Number of parameters

## Statistical Analysis

Calculate mean and standard deviation across five seeds.
Use paired comparisons to evaluate differences between
the standard and compact models.

## Expected Outputs

- Multi-seed experimental CSV files.
- Statistical analysis notebook.
- Quality and speed comparison figures.
- Reproducible Methods section.

## Status

Proposed experiment plan. Mentor confirmation pending.
