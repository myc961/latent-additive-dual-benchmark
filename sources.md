# 方法、论文与改动位置

[首页](README.md) · [五篇既有论文](papers/README.md) · [LA＋FMM 对照](papers/LA-FMM.md) · [复算](byloss/protocol.md#verify)

末列链接到[减法失效](diagnostics/target-specificity.md)与[批内方差坍缩](diagnostics/within-batch-variance.md)的诊断。归类表示实验目的。表中编号沿用实验登记编号。论文提供方法依据，所有本项目分数来自这里的双库实验。02 与 05 在推理时改变扰动潜向量，另外七项候选只改变训练目标。

| 配置 | 类别 | 位置 | 出处与理解 | 针对的漏洞 |
|---|---|---|---|---|
| [01 GAR 成对差](methods/01.md) | 本轮候选 | ⑥ 损失 | [Zhu、Yang、Jerby，ICML 2025](https://proceedings.mlr.press/v267/zhu25x.html)。仅引用设计依据，表中为项目改写后的结果。 | [减法失效](diagnostics/target-specificity.md) |
| [02 FR 收缩单靶](methods/02.md) | 本轮候选 | ② 扰动编码 | [Compressed Perturb-seq，Nature Biotechnology](https://pubmed.ncbi.nlm.nih.gov/37872410/)。仅引用设计依据，表中为项目改写后的结果。 | [减法失效](diagnostics/target-specificity.md) |
| [03 可见 WMSE](methods/03.md) | 本轮候选 | ⑥ 损失 | [Mejia等，ICML 2026](https://proceedings.mlr.press/v306/mejia26a.html)。仅引用设计依据，表中为项目改写后的结果。 | [减法失效](diagnostics/target-specificity.md)（基因加权） |
| [04 有限频率 ECF](methods/04.md) | 本轮候选 | ⑥ 损失 | [CF-GO-Net，2024预印本](https://arxiv.org/abs/2409.12610)。仅引用设计依据，表中为项目改写后的结果。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [05 稀疏掩码](methods/05.md) | 本轮候选 | ② 扰动编码 | [Bereket与Karaletsos，NeurIPS 2023，式1](https://papers.neurips.cc/paper_files/paper/2023/file/0001ca33ba34ce0351e4612b744b3936-Paper-Conference.pdf)。仅引用设计依据，表中为项目改写后的结果。 | [减法失效](diagnostics/target-specificity.md) |
| [06 软方向](methods/06.md) | 本轮候选 | ⑥ 损失 | [GEARS，2023在线，Methods p.10](https://cs.stanford.edu/people/jure/pubs/gears-natbio23.pdf)。仅引用设计依据，表中为项目改写后的结果。 | [减法失效](diagnostics/target-specificity.md)（效应方向） |
| [07 方差下限](methods/07.md) | 本轮候选 | ⑥ 损失 | [VICReg，ICLR 2022](https://arxiv.org/abs/2105.04906)。仅引用设计依据，表中为项目改写后的结果。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [08 ISL 软秩](methods/08.md) | 本轮候选 | ⑥ 损失 | [de Frutos等，2024公开稿，式2–3及ISL-slicing](https://arxiv.org/abs/2410.22381)。仅引用设计依据，表中为项目改写后的结果。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [19 切片 W₂](methods/19.md) | 本轮候选 | ⑥ 损失 | [Nguyen等，2022，§2](https://arxiv.org/abs/2203.13417)。仅引用设计依据，表中为项目改写后的结果。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [原版 LA](methods/Base.md) | 原版 | ①–⑤ | [PerturBench 论文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) · [上一版的实现说明](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/methods/Base.md) | 原版基线 |
| [Base＋MeanCorr](methods/MeanCorr.md) | 后处理对照 | ⑤ 后处理 | [本项目输出校正与 LA＋FMM 的区别](papers/LA-FMM.md)。外部论文用作比较。 | [方差坍缩](diagnostics/within-batch-variance.md)（输出校正） |
| [FR＋MeanCorr](methods/FR-MeanCorr.md) | 后处理对照 | ②＋⑤ | [本项目输出校正与 LA＋FMM 的区别](papers/LA-FMM.md)。外部论文用作比较。 | [减法失效](diagnostics/target-specificity.md) ＋ [方差坍缩](diagnostics/within-batch-variance.md) |
| [Base＋FT](methods/BaseFT.md) | 微调对照 | ⑥ 普通微调 | [PerturBench 论文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) · [上一版的实现说明](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/methods/BaseFT.md) | 普通微调对照 |
| [Base＋BB](methods/BaseBB.md) | 微调对照 | ⑥ 约束微调 | [PerturBench 论文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) · [上一版的实现说明](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/methods/BaseBB.md) | [减法失效](diagnostics/target-specificity.md)（约束微调） |
| [A2 线性扰动编码](methods/A2.md) | 历史方法 | ② 扰动编码 | [PerturBench 主干出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)。该变化由本项目设计，结果仅对应这里的实现。 | [减法失效](diagnostics/target-specificity.md) |
| [B1 分布匹配](methods/B1.md) | 历史方法 | ⑥ 损失 | [PerturBench 主干出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)。该变化由本项目设计，结果仅对应这里的实现。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [B2 残差跳连](methods/B2.md) | 历史方法 | ⑤＋⑥ | [PerturBench 主干出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)。该变化由本项目设计，结果仅对应这里的实现。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [B2-Fix 非负残差](methods/B2-Fix.md) | 历史方法 | ⑤＋⑥ | [PerturBench 主干出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)。该变化由本项目设计，结果仅对应这里的实现。 | [方差坍缩](diagnostics/within-batch-variance.md)（非负残差） |
| [B2-WMSE 加权残差](methods/B2-WMSE.md) | 历史方法 | ⑤＋⑥ | [PerturBench 主干出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)。该变化由本项目设计，结果仅对应这里的实现。 | [方差坍缩](diagnostics/within-batch-variance.md)（残差加权） |
