# D3 — Dataset Card

## Project
Small CNN Super-Resolution: SRCNN vs ESPCN

## Training Dataset
- Dataset: DIV2K
- Total available training images: 800
- Selected training images: 100
- Random seed: 42
- Color format: RGB
- Downsampling method: Bicubic
- Scaling factors: x2 and x4

## Training Pairs
- x2: 100 HR/LR pairs
- x4: 100 HR/LR pairs
- Total: 200 pairs

## Benchmark Datasets
- Set5: 5 verified pairs per scale
- Set14: 14 verified pairs per scale
- Evaluation scales: x2 and x4

## Preprocessing
Images were cropped to dimensions divisible by
the scaling factor and downsampled using bicubic
interpolation.

## Evaluation Metrics
- PSNR
- SSIM
- Inference time

## Limitations
Only 100 of the 800 DIV2K training images are used
in the initial experiments.
Bicubic degradation may not represent real-world
image degradation.

## Dataset Sources
- DIV2K: https://data.vision.ee.ethz.ch/cvl/DIV2K/
- Benchmarks: https://github.com/jbhuang0604/SelfExSR

## Current Status
Dataset preparation and visual inspection completed.
Model training and quantitative evaluation are pending.
