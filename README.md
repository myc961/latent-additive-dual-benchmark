# LatentAdditive · GSE90063 单靶零测 · 全部12方向

## 两个待解决的模型漏洞

| 点击查看原理、证据与反例 | 实验中观察到的现象 |
|---|---|
| **[漏洞一 · 减法失效](diagnostics/target-specificity.md)** | 能否从组合扰动中分辨隐藏单靶的独有效应？原版在 GSE90063 仅 9/72 组胜过三靶公共均值，在 GSE211862 则为 72/72。 |
| **[漏洞二 · 批内方差坍缩](diagnostics/within-batch-variance.md)** | 同一批次、同一靶点下，预测细胞彼此过于相似。原版的预测与实测方差比均值在两库分别为 3.88×10⁻⁷ 和 8.83×10⁻⁸。 |

以上诊断按每库 12 个方向 × 6 个种子统计。历史9方向页是本库完整12方向中的 P2–P4 子集，供旧口径复核。**表末“针对的漏洞”标注设计目的，点击可核对实际效果。** 原版与普通微调仅作对照。

[GSE90063 · 全部12方向](README.md#ranking) · [GSE211862 · 全部12方向](gse211862.md#ranking) · [历史9方向子集](small9.md#ranking)

> **最新有效结果**：[Phase 1 十一项双库正式结果](phase1_11_methods.md)。该页与旧的方向汇总页分开，避免把候选筛选结果误读为 Top‑3 全数据扩展。 · [论文中的性能变化](#paper-results) · [方法与论文](sources.md) · [同起点对照](byloss/README.md) · [逐靶曲线](byloss/plots/README.md) · [复算](byloss/protocol.md#verify)

<a id="byloss"></a>
<a id="ranking"></a>

## GSE90063 · 全部12方向 · 合并评分与取舍

**① 对照与扰动输入 → ② 两个 MLP 提取特征 → ③ 逐维相加 → ④ 原 MLP 解码 → ⑤ 扰动后基因表达**。⑥ 表示训练损失或参数更新。

4 个三靶组合各轮流隐藏一个靶点，共 12 个方向。按 7 个捕获批次等权评分。本页是 GSE90063 的完整12方向主表。本页共 **19 个配置**，每项 12 个方向 × 6 个种子。被隐藏的单靶在训练和验证中均为 0 个细胞。

原版 Cosine logFC 为 **0.713501**。本轮已验收的 9 种候选中，[02 FR 收缩单靶](methods/02.md) 最高，达到 **0.726031**（+0.012530）。换到 [GSE211862](gse211862.md#ranking)，FR 的均值低于原版。

**分布与单靶方向要分开看。** 只给原版加 [MeanCorr](methods/MeanCorr.md)，MMD PCA 降低 **93.27%**，Cosine 改变 +1.08e-07。[两因素对照与 LA＋FMM 的区别](papers/LA-FMM.md)

🟪 本轮候选　🔹 历史方法　🟧 输出校正　🟨 普通微调　🟦 约束微调　⬜ 原版。按 **Cosine logFC** 降序，粗体为各列最优。点击列名查看公式，点击方法名查看原理、逐靶结果与训练曲线。

| 方法或对照 | [改动位置](columns.md#position) | [Cosine logFC ↑](columns.md#cosine-logfc) | [MMD PCA ↓](columns.md#mmd-pca) | [RMSE ↓](columns.md#rmse) | [较原版 Δ](columns.md#delta) | [上涨方向](columns.md#directions-up) | [取舍与依据](columns.md#interpretation) | 针对的漏洞 |
|---|---|---:|---:|---:|---:|---:|---|---|
| 🟦 [Base＋BB](methods/BaseBB.md) | ⑥ 约束微调 | **0.727772** | 5.700940 | **0.094690** | **+0.014271** | **11/12** | 用 BB−FT 隔离约束贡献。单批单列。 | [减法失效](diagnostics/target-specificity.md)（约束微调） |
| 🟧 [FR＋MeanCorr](methods/FR-MeanCorr.md) | ②＋⑤ | 0.726031 | **0.362079** | 0.094809 | +0.012530 | 8/12 | 同时改变两处。请看两因素对照。 | [减法失效](diagnostics/target-specificity.md) ＋ [方差坍缩](diagnostics/within-batch-variance.md) |
| 🟪 [02 FR 收缩单靶](methods/02.md) | ② 扰动编码 | 0.726031 | 5.705869 | 0.094809 | +0.012530 | 8/12 | 检验共现信息能否改善单靶方向。两库结果相反。 | [减法失效](diagnostics/target-specificity.md) |
| 🟨 [Base＋FT](methods/BaseFT.md) | ⑥ 普通微调 | 0.713745 | 5.751598 | 0.098134 | +0.000244 | 7/12 | 同预算对照。基准为未微调的 Base。 | 普通微调对照 |
| 🟧 [Base＋MeanCorr](methods/MeanCorr.md) | ⑤ 后处理 | 0.713501 | 0.387286 | 0.098212 | +1.08e-07 | **11/12** | 零训练对照。检验只调整细胞离散程度能改变多少 MMD。 | [方差坍缩](diagnostics/within-batch-variance.md)（输出校正） |
| ⬜ [原版 LA](methods/Base.md) | ①–⑤ | 0.713501 | 5.754629 | 0.098212 | — | — | 共同对照，保留双编码器、加法和解码器。 | 原版基线 |
| 🟪 [08 ISL 软秩](methods/08.md) | ⑥ 损失 | 0.708046 | 5.761937 | 0.099402 | -0.005455 | 3/12 | 约束投影秩。用实际方差比检验效果。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| 🔹 [A2 线性扰动编码](methods/A2.md) | ② 扰动编码 | 0.707004 | 5.747968 | 0.098913 | -0.006497 | 2/12 | 检验强制潜空间线性叠加的收益。 | [减法失效](diagnostics/target-specificity.md) |
| 🟪 [05 稀疏掩码](methods/05.md) | ② 扰动编码 | 0.706043 | 5.769201 | 0.099954 | -0.007458 | 0/12 | 新增 192 参数。检查第二个库的收益能否迁移。 | [减法失效](diagnostics/target-specificity.md) |
| 🟪 [03 可见 WMSE](methods/03.md) | ⑥ 损失 | 0.704844 | 5.768902 | 0.100178 | -0.008657 | 0/12 | 验证纯 Base 上的加权收益。和 B2-WMSE 分列。 | [减法失效](diagnostics/target-specificity.md)（基因加权） |
| 🟪 [06 软方向](methods/06.md) | ⑥ 损失 | 0.678674 | 5.787402 | 0.104652 | -0.034827 | 0/12 | 直接约束上调与下调，单独检查幅度。 | [减法失效](diagnostics/target-specificity.md)（效应方向） |
| 🟪 [04 有限频率 ECF](methods/04.md) | ⑥ 损失 | 0.674417 | 5.638774 | 0.102878 | -0.039084 | 0/12 | 有限频率约束。文献依据为预印本。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| 🟪 [19 切片 W₂](methods/19.md) | ⑥ 损失 | 0.646859 | 5.885100 | 0.122440 | -0.066642 | 0/12 | 对齐投影上的分布，另查均值和无效分量。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| 🟪 [07 方差下限](methods/07.md) | ⑥ 损失 | 0.629703† | 5.880576 | 0.125437 | -0.083798 | 0/12 | 单侧方差约束。需同时检查均值误差。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| 🟪 [01 GAR 成对差](methods/01.md) | ⑥ 损失 | 0.558656† | 5.864513 | 0.136385 | -0.154845 | 0/12 | 约束可见组合的差值。检查无效 logFC 和负表达。 | [减法失效](diagnostics/target-specificity.md) |
| 🔹 [B2-WMSE 加权残差](methods/B2-WMSE.md) | ⑤＋⑥ | 0.532546 | 0.387982 | 0.113999 | -0.180955 | 0/12 | 与 B2-Fix 配对判断加权影响。 | [方差坍缩](diagnostics/within-batch-variance.md)（残差加权） |
| 🔹 [B2-Fix 非负残差](methods/B2-Fix.md) | ⑤＋⑥ | 0.523468 | 0.390210 | 0.114788 | -0.190033 | 0/12 | 输出非负不保证靶点方向正确。 | [方差坍缩](diagnostics/within-batch-variance.md)（非负残差） |
| 🔹 [B2 残差跳连](methods/B2.md) | ⑤＋⑥ | 0.328325 | 0.416449 | 0.124275 | -0.385176 | 0/12 | 分布得分和均值精度可能反向变化。 | [方差坍缩](diagnostics/within-batch-variance.md) |
| 🔹 [B1 分布匹配](methods/B1.md) | ⑥ 损失 | 0.258866† | 3.199979 | 0.291174 | -0.454634 | 0/12 | 无效 logFC 较多。优先查看严格口径。 | [方差坍缩](diagnostics/within-batch-variance.md) |

† 表示至少一组有无效 logFC 分量。上表沿用封存分数，严格比较见下表。小于显示精度的变化保留在 [CSV](data/ranking.csv) 中。

### 严格配对与异常分量

剔除任一侧存在无效 logFC 的整组配对后，再分别计算方法和同组 Base 的余弦差。各行的保留样本不同，不据此重新排名。

| 方法 | 原始组数 | 剔除组数 | 剩余组数 | 严格 Cosine ↑ | 严格 Δ | 针对的漏洞 |
|---|---:|---:|---:|---:|---:|---|
| [07 方差下限](methods/07.md) | 72 | 1 | 71 | 0.633343 | -0.081686 | [方差坍缩](diagnostics/within-batch-variance.md) |
| [01 GAR 成对差](methods/01.md) | 72 | 14 | 58 | 0.618316 | -0.119810 | [减法失效](diagnostics/target-specificity.md) |
| [B1 分布匹配](methods/B1.md) | 72 | 61 | 11 | 0.467611 | -0.284852 | [方差坍缩](diagnostics/within-batch-variance.md) |

<a id="paper-results"></a>

## 论文中的性能变化

| 论文改动 | 原文任务 | Cosine logFC ↑ | MMD PCA ↓ | RMSE mean ↓ |
|---|---|---:|---:|---:|
| [LA＋FMM](papers/LA-FMM.md) | [Srivatsan20 · 表 7](https://arxiv.org/pdf/2605.11258#page=20) | 0.47 → 0.45 | 1.65 → 0.13 | 0.017 → 0.018 |
| [LA（scGPT）](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/papers/LA-scGPT.md) | [Srivatsan20 · 表 2 与表 5](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/papers/README.md) | 0.45 → 0.50 | — | 0.018 → 0.017 |

每行对照均来自同一篇论文。外部任务与本项目分开列示。[五篇文献索引](papers/README.md) · [同一检查点能解释多少变化](papers/LA-FMM.md#contrast)

## 指标不是同一个生物学问题

请先看[列名、计算方法和生物学解释](columns.md#指标的生物学含义与证据边界)。Cosine logFC 评价隐藏靶点的表达变化方向，MMD PCA 评价预测细胞群体的整体分布距离，RMSE 评价 2,000 个基因的平均表达误差。MMD PCA 大幅下降而 Cosine 不升，只能说明分布更接近，不能单独证明单靶方向、均值表达或生物机制得到改善。三项指标必须和 same_r、逐方向反例一起解读。

## 发布范围

2026-12-25 · 截至第三批正式验收。11 项中的 9 项已验收，共 1,296 个候选组合。09 中心化 Sinkhorn 与 10 纯 Monge Gap 尚无本版可用的正式验收结果。历史配置和输出校正不计入 11 项。这里的排序仅描述已封存测试表现，后续选法只允许使用可见验证信息。

[双库逐组分数](data/paired.csv) · [三表汇总](data/ranking.csv) · [数据说明](data/README.md) · [上版项目](https://github.com/myc961/latent-additive-cosine-logfc) · [返回表首](#ranking)

## LA Decoder 新实验预览

- [GSE211862 12方向 · A2 + CatBoost/TabM](methods/LA-Decoder-GBDT-TabM.md)

当前链接展示的是新实验的可见验证预览。正式 144 组训练和独立评分完成后，最终表格会在同一页面补齐。


## Figures

[Open the Phase 1 figure index](figures/README.md)
