# 划分、配对和复算

[首页](../README.md#ranking) · [GSE90063 全部方向](../all.md#ranking) · [GSE211862](../gse211862.md#ranking) · [指标定义](../columns.md) · [逐组分数](../data/paired.csv)

## 12 个方向的含义

每组三个靶点轮流充当隐藏目标 A，其余两者记为 B、C。训练可以见到对照、B、C、BC、AB、AC、ABC。A 的单靶实测细胞在本折训练和验证均不可见。一个方向对应一次“在哪个三靶组隐藏哪一个靶点”的问题，数据里的扰动组合数另计。

| 数据集 | 三靶组 | 每个靶点各隐藏一次 | 范围 |
|---|---|---|---|
| GSE90063 | P1 | Nfkb1、Stat1、Stat3 | 12 方向 |
| GSE90063 | P2 | Nfkb1、Rel、Stat1 | 9 与 12 方向 |
| GSE90063 | P3 | Nfkb1、Spi1、Stat1 | 9 与 12 方向 |
| GSE90063 | P4 | Maff、Nfkb1、Stat1 | 9 与 12 方向 |
| GSE211862 | P1 | Ascl1、Myod1、Pou5f1 | 12 方向 |
| GSE211862 | P2 | Ascl1、Hnf1a、Pou5f1 | 12 方向 |
| GSE211862 | P3 | Hnf1a、Myod1、Pou5f1 | 12 方向 |
| GSE211862 | P4 | Ascl1、Hnf1a、Myod1 | 12 方向 |

## 从训练到汇总

1. 固定各折细胞划分和 2,000 个基因。6 个随机种子为 42、314、2718、51735、44345、37769。保持同一方向、同一种子与 Base 配对。
2. 只用可见条件验证选轮，独立封存预测。隐藏单靶实测只用于评分。各方法的实际选中步见[索引](data/index.csv)。
3. 汇总三指标时按捕获批次、方向和种子等权平均。按测试细胞数加权的诊断另见[列说明](../columns.md#interpretation)。9 方向用于与上一版小样本表同范围查看。
4. 同一测试集已有多轮探索，结果用于描述已完成实验的差异。旧 ATE-Pearson、不同基因面板、外部论文结果及新增未经评分的方向均不并入本表。

[公开任务协议与划分](https://github.com/myc961/triplet-single-target-recovery/tree/main/protocol) · [上一版 GSE90063 协议](https://github.com/myc961/latent-additive-cosine-logfc/blob/6e81fca4bb51cde0f1a2c3ccb80a811cecc6fc84/byloss/protocol.md)

<a id="verify"></a>

## 复算汇总表

在仓库根目录，用 Python 3.10 或更新版本执行。仅用标准库，不需要 GPU。第一条命令检查已发布的汇总，第二条把复算结果输出到终端。

~~~sh
python rankings.py --check
python rankings.py
~~~

[复算脚本](../rankings.py) 从 [2,736 条逐组分数](../data/paired.csv) 重建 [57 行汇总](../data/ranking.csv)，含严格配对、上涨方向和三查询诊断。该过程可以核对汇总过程。仓库不含原始单细胞矩阵、逐细胞预测和检查点权重，无法仅靠这些表从头训练模型或重算 PCA 投影。发布分数与较早的 GSE90063 表在末位可能有浮点差异，配对一律使用本版同折同种子的 Base。

## 证据限制

GSE90063 历史 FT 与 BB 只有完整的 A 查询分数，缺少对应的 B、C 三查询记录。B2-Fix 沿用封存的 A 和同检查点三查询批均值。GSE211862 部分早期初始化指纹由固定随机种子重建，不能视为当时直接存下的指纹。单批的 BB 按 Support 解读。
