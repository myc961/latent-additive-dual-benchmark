# LA Decoder 接入 GBDT 与 TabM

本页记录新实验的第一张真实配置预览。它与旧的 FR、MeanCorr、BaseFT 和 BaseBB 结果分开保存。

## 当前预览

![GSE211862 panel1 Ascl1 CatBoost seed42](../figures/new_experiment_preview/GSE211862_panel1_Ascl1_CatBoost_seed42.png)

[查看原图 PNG](../figures/new_experiment_preview/GSE211862_panel1_Ascl1_CatBoost_seed42.png) · [查看矢量图 SVG](../figures/new_experiment_preview/GSE211862_panel1_Ascl1_CatBoost_seed42.svg) · [查看 PDF](../figures/new_experiment_preview/GSE211862_panel1_Ascl1_CatBoost_seed42.pdf) · [查看数据与来源](../figures/new_experiment_preview/source.json)

## 新实验参数

| 项目 | 当前设置 |
| --- | --- |
| 数据集 | GSE211862 |
| 方向范围 | 完整 12 个冻结方向 |
| 主干 | Phase 1 已验收的 A2 LatentAdditive 主干 |
| 特征 | 冻结 `z_add`，32 维 |
| 输出 | 2,000 个基因 |
| 表格模型 | CatBoost，MultiRMSE，最大 300 次迭代，验证集早停 |
| 梯度模型 | 官方 TabM，4 个 ensemble heads，2 个 blocks，`d_block=64`，AdamW |
| 随机种子 | 42、314、2718、51735、44345、37769 |
| 训练数据 | 仅冻结的可见 train/validation 数组 |
| 隐藏测试集 | 训练阶段拒读，训练完成后由独立评分步骤处理 |

## 这张图的口径

当前图使用 `GSE211862 / panel1 / Ascl1 / CatBoost / seed 42`。散点把可见验证细胞的表达相对同批对照参考转换为效应，用于检查卡片布局和训练输出。它不是隐藏单靶最终评分。

图中显示的 Effect Pearson、Effect R²、Top20 Pearson 和 Top20 R² 属于辅助可视化指标。正式汇总仍使用 Cosine logFC、MMD PCA、RMSE 和 same_r。正式 144 组训练和独立评分完成后，最终卡片会替换当前预览并保留同一参数表。

## 当前状态

工程门控已通过。正式训练正在串行执行，当前预览不代表 144 组最终结果，也不用于方法排名。
