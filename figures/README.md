# Phase 1 figure index

This directory belongs to the public `latent-additive-dual-benchmark` repository. It contains figures for the old Phase 1 benchmark. The external GBDT/TabM experiment is kept in a separate repository and is not linked here.

## Sealed scatter plot

[Open the PNG scatter plot](scatter/GSE90063_panel1_Nfkb1_seed42_Base_vs_FR-MeanCorr.png) · [SVG](scatter/GSE90063_panel1_Nfkb1_seed42_Base_vs_FR-MeanCorr.svg) · [PDF](scatter/GSE90063_panel1_Nfkb1_seed42_Base_vs_FR-MeanCorr.pdf) · [Source and scope](scatter/GSE90063_panel1_Nfkb1_seed42_Base_vs_FR-MeanCorr.source.json)

The figure uses a sealed post-prediction scorer for `GSE90063 / panel1 / Nfkb1 / seed 42`. It compares the original Base prediction with `FR + MeanCorr`, with measured single-target effects on the x-axis and predicted single-target effects on the y-axis. The points cover 7 batches × 3 targets × 2,000 genes. This is a representative figure. The public repository does not contain point-level sealed arrays for every Phase 1 method, so method-specific scatter plots are not fabricated.

## Existing Phase 1 curve assets

The repository already contains the full train/visible-validation curve atlas in [`byloss/plots/README.md`](../byloss/plots/README.md). The method pages below link to those assets and to this figure index.

## Method pages

| Method | Page |
|---|---|
| 01 GAR | [`methods/01.md`](../methods/01.md) |
| 02 FR | [`methods/02.md`](../methods/02.md) |
| 03 WMSE | [`methods/03.md`](../methods/03.md) |
| 04 ECF | [`methods/04.md`](../methods/04.md) |
| 05 Sparse mask | [`methods/05.md`](../methods/05.md) |
| 06 Soft direction | [`methods/06.md`](../methods/06.md) |
| 07 Variance floor | [`methods/07.md`](../methods/07.md) |
| 08 ISL soft rank | [`methods/08.md`](../methods/08.md) |
| 09 Centered Sinkhorn | [`methods/09.md`](../methods/09.md) |
| 10 Monge Gap | [`methods/10.md`](../methods/10.md) |
| 19 Sliced W2 | [`methods/19.md`](../methods/19.md) |

[Back to the Phase 1 summary](../phase1_11_methods.md)
