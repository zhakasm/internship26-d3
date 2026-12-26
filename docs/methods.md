# Methods

Task ID: D3
Intern ID: I18
Student: Sabyrova Zharkynai
Group: COMFCI-24

## 1. Experimental Design

This study investigates the relationship between
reconstruction quality, model complexity, and CPU
inference speed in small convolutional neural networks
for image super-resolution.

The main experiments compare three methods:
Bicubic interpolation, SRCNN, and ESPCN.

An additional ablation study compares Standard ESPCN
with Compact ESPCN at x2 and x4 upscale factors.

## 2. Datasets and Preprocessing

DIV2K was used for model training. A subset of 100
images was selected from 800 training images using
random seed 42.

For the ESPCN ablation experiments, 50 randomly
positioned patches were extracted from each selected
image, producing 5,000 training samples per scale.

The high-resolution patch size was 48 x 48 pixels.
Low-resolution patches were generated using bicubic
downsampling.

The corresponding input sizes were:

- x2: 24 x 24 pixels.
- x4: 12 x 12 pixels.

Images were processed using the luminance (Y) channel
and normalized to the range [0, 1].

Set5 and Set14 were used as separate test benchmarks,
containing 5 and 14 images, respectively.

## 3. Super-Resolution Methods

### Bicubic Interpolation

Bicubic interpolation was used as a non-learning
baseline. It requires no training and contains
no trainable parameters.

### SRCNN

SRCNN performs reconstruction on previously upscaled
images using convolutional layers with ReLU activation.

The implemented network contains 8,129 trainable
parameters.

### ESPCN

ESPCN performs feature extraction directly in
low-resolution space and uses PixelShuffle for
the final upscaling operation.

The Standard ESPCN architecture uses:

- First convolution: 64 feature channels, 5 x 5 kernel.
- Second convolution: 32 feature channels, 3 x 3 kernel.
- Final convolution: scale squared output channels.
- Tanh activation and PixelShuffle.

The Compact ESPCN variant reduces the feature
channels from 64 and 32 to 32 and 16.

| Model | x2 parameters | x4 parameters |
|---|---:|---:|
| Bicubic | 0 | 0 |
| SRCNN | 8129 | 8129 |
| ESPCN Standard | 21284 | 24752 |
| ESPCN Compact | 6036 | 7776 |

## 4. Training Configuration

Models were implemented using Python and PyTorch
in Google Colab.

The training configuration was:

- Optimizer: Adam.
- Learning rate: 0.001.
- Loss function: Mean Squared Error (MSE).
- Training epochs: 10.
- SRCNN batch size: 32.
- ESPCN batch size: 64.
- Upscale factors: x2 and x4.

The Week 3 ablation models were trained using
an NVIDIA Tesla T4 GPU.

## 5. Evaluation Protocol

The final unified evaluation protocol measures:

- PSNR: pixel-level reconstruction quality in dB.
- SSIM: structural similarity.
- CPU inference time in milliseconds.
- Number of trainable parameters.

Quality metrics were calculated on the luminance
channel after removing boundary pixels according
to the upscale factor.

CPU latency was measured after one warm-up prediction,
followed by ten timed repetitions for each image.

The median latency was recorded for each image,
and the results were averaged across each dataset.

Image loading and checkpoint loading were excluded
from the timed operation.

The Week 3 evaluation used one PyTorch CPU thread.

## 6. Ablation and Robustness Study

The ablation study investigates the effect of
reducing the number of ESPCN feature channels.

Two architectures were evaluated:

- ESPCN Standard: 64 and 32 channels.
- ESPCN Compact: 32 and 16 channels.

Each architecture was trained independently
for x2 and x4 using five random seeds:

42, 43, 44, 45, and 46.

The training image selection and patch sampling
were kept fixed across runs.

This produced:

- 20 trained models.
- 380 individual image evaluations.
- 40 experimental configurations.
- 160 metric records.

## 7. Statistical Analysis

For each model, dataset, scale, and metric,
the mean and sample standard deviation were
calculated across five random seeds.

An exact paired sign-flip permutation test
was used to compare PSNR and SSIM between
Standard and Compact ESPCN.

Eight statistical comparisons were performed.

The Holm correction was applied to control
for multiple comparisons, with a significance
threshold of 0.05.

CPU latency and parameter counts were analyzed
descriptively.

## 8. Error Analysis

Image-level PSNR and SSIM values were averaged
across the five seeds.

Differences between Standard and Compact ESPCN
were examined across 38 image-scale pairs to
identify cases with the largest reconstruction
quality losses.

## 9. Reproducibility

The experimental notebooks, configuration files,
CSV results, training image list, and visualization
scripts are organized in the GitHub repository.

Model checkpoints are stored in Google Drive.

The ablation figures can be regenerated using:

    python scripts/make_figures.py

## 10. Limitations

The models were trained using only 100 DIV2K images
and evaluated on two relatively small test datasets.

Only two upscale factors and five training seeds
were investigated in the ablation study.

CPU latency depends on hardware and runtime conditions.

The small number of seeds limits statistical power.
Non-significant differences should not be interpreted
as proof of equivalent reconstruction quality.

Week 2 and Week 3 CPU measurements should not be
directly compared without confirming identical
runtime conditions.
