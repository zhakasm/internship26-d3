# D3 — Literature review (v0)

Preliminary synthesis of published research. No project experiments have been conducted for this review.

## Research question
How do model size and upscale factor affect PSNR/SSIM and CPU inference speed in small super-resolution CNNs?

## Literature notes

### Dong et al. (2016) — Image Super-Resolution Using Deep Convolutional Networks
SRCNN; bicubic pre-upscaling and convolution. Authors report improvement over bicubic and explore speed/quality trade-offs. HR-space computation; CPU timing must be measured locally.

Source: [https://doi.org/10.1109/TPAMI.2015.2439281](https://doi.org/10.1109/TPAMI.2015.2439281); [accessible text](https://arxiv.org/abs/1501.00092).

### Shi et al. (2016) — Real-Time Single Image and Video Super-Resolution Using an Efficient Sub-Pixel Convolutional Neural Network
LR-space CNN; sub-pixel convolution. Authors report +0.15 dB on images and +0.39 dB on videos; real-time 1080p on K2 GPU. GPU results do not establish CPU latency.

Source: [https://doi.org/10.1109/CVPR.2016.207](https://doi.org/10.1109/CVPR.2016.207); [accessible text](https://arxiv.org/abs/1609.05158).

### Agustsson & Timofte (2017) — NTIRE 2017 Challenge on Single Image Super-Resolution: Dataset and Study
DIV2K dataset and challenge evaluation. Introduces DIV2K and reports advances on standard benchmarks. Challenge results depend on degradation and evaluation protocol.

Source: [https://doi.org/10.1109/CVPRW.2017.150](https://doi.org/10.1109/CVPRW.2017.150); [accessible text](https://openaccess.thecvf.com/content_cvpr_2017_workshops/w12/papers/Agustsson_NTIRE_2017_Challenge_CVPR_2017_paper.pdf).

### Wang et al. (2004) — Image Quality Assessment: From Error Visibility to Structural Similarity
Full-reference SSIM. Introduces SSIM as a complement to pixel-error metrics. Requires aligned reference; not a complete perceptual assessment.

Source: [https://doi.org/10.1109/TIP.2003.819861](https://doi.org/10.1109/TIP.2003.819861); [accessible text](https://www.cns.nyu.edu/pub/lcv/wang03-reprint.pdf).

### Lim et al. (2017) — Enhanced Deep Residual Networks for Single Image Super-Resolution
EDSR and MDSR. Authors report improved benchmark performance and NTIRE 2017 challenge win. Larger models are outside the compact-model experiment.

Source: [https://doi.org/10.1109/CVPRW.2017.151](https://doi.org/10.1109/CVPRW.2017.151); [accessible text](https://arxiv.org/abs/1707.02921).

## Proposed experiment
Compare SRCNN and ESPCN against bicubic interpolation using a fixed DIV2K training subset and held-out validation data. Reserve Set5 and Set14 for final testing. Use identical degradation, scale, evaluation color space and border handling. Record parameter counts and CPU latency with a fixed thread count, warm-up and repeated timing. Hypothesis: ESPCN may reduce CPU latency by operating in LR space; quality and speed must be measured rather than assumed.

## Next steps
Verify full-text tables and protocols, add the NTIRE challenge report recommended by the DIV2K dataset maintainers, and finalize the experimental configuration with the mentor.
