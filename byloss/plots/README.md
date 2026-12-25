# 逐靶训练与验证曲线

[首页](../../README.md) · [选轮索引](../data/index.csv) · [GSE90063 数据](../data/GSE90063_curves.zip) · [GSE211862 数据](../data/GSE211862_curves.zip)

每张图由 12 个方向、每个方向 6 个种子的原始曲线构成。左侧训练，右侧验证，圆点标出实际选中的检查点。各子图独立定标，标注 log y 的子图为对数纵轴。零训练校正复用对应原曲线。

| 方法 | GSE90063 | GSE211862 | 说明 |
|---|---|---|---|
| [01 GAR 成对差](../../methods/01.md) | [12 方向](GSE90063_01.png) | [12 方向](GSE211862_01.png) | 原始逐轮记录 |
| [02 FR 收缩单靶](../../methods/02.md) | [12 方向](GSE90063_02.png) | [12 方向](GSE211862_02.png) | 原始逐轮记录 |
| [03 可见 WMSE](../../methods/03.md) | [12 方向](GSE90063_03.png) | [12 方向](GSE211862_03.png) | 原始逐轮记录 |
| [04 有限频率 ECF](../../methods/04.md) | [12 方向](GSE90063_04.png) | [12 方向](GSE211862_04.png) | 原始逐轮记录 |
| [05 稀疏掩码](../../methods/05.md) | [12 方向](GSE90063_05.png) | [12 方向](GSE211862_05.png) | 原始逐轮记录 |
| [06 软方向](../../methods/06.md) | [12 方向](GSE90063_06.png) | [12 方向](GSE211862_06.png) | 原始逐轮记录 |
| [07 方差下限](../../methods/07.md) | [12 方向](GSE90063_07.png) | [12 方向](GSE211862_07.png) | 原始逐轮记录 |
| [08 ISL 软秩](../../methods/08.md) | [12 方向](GSE90063_08.png) | [12 方向](GSE211862_08.png) | 原始逐轮记录 |
| [19 切片 W₂](../../methods/19.md) | [12 方向](GSE90063_19.png) | [12 方向](GSE211862_19.png) | 原始逐轮记录 |
| [原版 LA](../../methods/Base.md) | [12 方向](GSE90063_Base.png) | [12 方向](GSE211862_Base.png) | 原始逐轮记录 |
| [Base＋MeanCorr](../../methods/MeanCorr.md) | [12 方向](GSE90063_Base.png) | [12 方向](GSE211862_Base.png) | 复用 原版 LA |
| [FR＋MeanCorr](../../methods/FR-MeanCorr.md) | [12 方向](GSE90063_02.png) | [12 方向](GSE211862_02.png) | 复用 02 FR 收缩单靶 |
| [Base＋FT](../../methods/BaseFT.md) | [12 方向](GSE90063_BaseFT.png) | [12 方向](GSE211862_BaseFT.png) | 第 0–40 步 |
| [Base＋BB](../../methods/BaseBB.md) | [12 方向](GSE90063_BaseBB.png) | [12 方向](GSE211862_BaseBB.png) | 第 0–40 步 |
| [A2 线性扰动编码](../../methods/A2.md) | [12 方向](GSE90063_A2.png) | [12 方向](GSE211862_A2.png) | 原始逐轮记录 |
| [B1 分布匹配](../../methods/B1.md) | [12 方向](GSE90063_B1.png) | [12 方向](GSE211862_B1.png) | 原始逐轮记录 |
| [B2 残差跳连](../../methods/B2.md) | [12 方向](GSE90063_B2.png) | [12 方向](GSE211862_B2.png) | 原始逐轮记录 |
| [B2-Fix 非负残差](../../methods/B2-Fix.md) | [12 方向](GSE90063_B2-Fix.png) | [12 方向](GSE211862_B2-Fix.png) | 原始逐轮记录 |
| [B2-WMSE 加权残差](../../methods/B2-WMSE.md) | [12 方向](GSE90063_B2-WMSE.png) | [12 方向](GSE211862_B2-WMSE.png) | 原始逐轮记录 |
