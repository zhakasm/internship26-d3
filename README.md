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

## Final Experimental Results (Version 2)

The final experiment compares Bicubic interpolation, SRCNN, and ESPCN for single-image super-resolution using the Set5 and Set14 benchmark datasets at ×2 and ×4 scaling factors.

### Experimental Setup

- Task ID: D3
- Intern ID: I18
- Training dataset: DIV2K
- Test datasets: Set5 and Set14
- Random seed: 42
- Evaluation device: CPU
- Evaluation metrics: PSNR, SSIM, CPU inference time, and model parameters

### Final Results

| Dataset | Scale | Model | PSNR (dB) | SSIM | CPU Time (ms) |
|---|---|---|---:|---:|---:|
| Set14 | ×2 | Bicubic | 28.9899 | 0.8705 | 1.9799 |
| Set14 | ×2 | SRCNN | 29.9090 | 0.8929 | 250.7443 |
| Set14 | ×2 | ESPCN | 29.9126 | 0.8944 | 53.3243 |
| Set14 | ×4 | Bicubic | 24.7624 | 0.6997 | 1.7878 |
| Set14 | ×4 | SRCNN | 25.2459 | 0.7274 | 247.4664 |
| Set14 | ×4 | ESPCN | 25.1059 | 0.7188 | 11.1751 |
| Set5 | ×2 | Bicubic | 32.3251 | 0.9291 | 0.9506 |
| Set5 | ×2 | SRCNN | 33.4533 | 0.9389 | 97.1019 |
| Set5 | ×2 | ESPCN | 33.3811 | 0.9382 | 20.9749 |
| Set5 | ×4 | Bicubic | 27.1032 | 0.8061 | 1.0025 |
| Set5 | ×4 | SRCNN | 27.7899 | 0.8286 | 96.3758 |
| Set5 | ×4 | ESPCN | 27.5778 | 0.8088 | 5.4294 |

### Model Complexity

- Bicubic: 0 trainable parameters
- SRCNN: 8,129 trainable parameters
- ESPCN ×2: 21,284 trainable parameters
- ESPCN ×4: 24,752 trainable parameters

### Key Findings

Both neural network models outperform Bicubic interpolation in PSNR and SSIM across all four benchmark configurations.

SRCNN achieves the highest reconstruction quality in three of the four configurations, while ESPCN achieves the best results on Set14 at ×2 scaling.

ESPCN provides approximately 4.6–22.1 times faster CPU inference than SRCNN in the recorded experiments, demonstrating a favorable balance between reconstruction quality and computational efficiency.

### Final Deliverables

- `results_v2.csv` — 48 standardized metric records
- `results/comparison_table_v2.csv` — aggregated comparison
- `results/per_image_v2.csv` — 114 image-model evaluations
- `figures/` — comparative visualizations
- `models/` — trained model weights
- `notebooks/04_unified_evaluation.ipynb` — final evaluation notebook

Version 2 supersedes Version 1 for the final comparative analysis. Earlier results are retained for experimental history.

### Conclusion

The experimental results demonstrate that deep learning-based super-resolution improves image reconstruction quality compared with traditional Bicubic interpolation. SRCNN provides strong reconstruction quality, while ESPCN offers a practical alternative for applications requiring faster CPU inference.

The reported execution times are specific to the experimental environment and may vary across hardware and software configurations.
