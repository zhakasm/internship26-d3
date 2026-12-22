# Research Proposal — D3

**Title:** Small CNN Super-Resolution: SRCNN vs ESPCN  
**Student:** Zharkynai Sabyrova  
**Intern ID:** I18  
**Task ID:** D3

## Research Question

How do SRCNN and ESPCN compare in image reconstruction quality, computational efficiency, and model complexity at ×2 and ×4 upscaling factors?

## Hypotheses

- Both CNN models are expected to outperform bicubic interpolation in reconstruction quality.
- ESPCN is expected to provide faster inference than SRCNN.
- Reconstruction quality is expected to decrease at higher upscaling factors.

## Data

A reproducible subset of 100 images from the DIV2K training dataset is selected using random seed 42. Low-resolution images are generated using bicubic downsampling. Set5 and Set14 are used as independent evaluation datasets.

## Methodology and Metrics

SRCNN and ESPCN will be implemented and evaluated under comparable experimental conditions. Bicubic interpolation serves as the baseline.

Evaluation metrics:

- PSNR (dB)
- SSIM
- CPU inference time (ms)
- Number of model parameters

## Risks and Limitations

Limited computational resources, training time, small training subset, and differences in image preprocessing may affect experimental results.

## Timeline

- Week 1: Literature review, environment setup, dataset preparation, and bicubic baseline.
- Week 2: SRCNN and ESPCN implementation, training, and preliminary results.
- Week 3: Multi-seed experiments, comparative analysis, and methods draft.
- Week 4: Final report, poster, presentation, and repository release.

## Expected Outcome

A reproducible comparison of SRCNN and ESPCN, identifying trade-offs between image quality, inference speed, and model complexity.
