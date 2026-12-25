# 分数与曲线数据字典

[首页](../README.md) · [指标公式](../columns.md) · [复算](../byloss/protocol.md#verify)

[paired.csv](paired.csv) 每行唯一对应一个数据集、一个冻结方向、一个随机种子和一个配置。2 个数据集 × 12 方向 × 6 种子 × 19 配置 = 2,736 行。输出校正与原始预测使用相同检查点，不增加训练组数。

| 列 | 含义 |
|---|---|
| dataset、fold、seed、method | 数据集、方向、种子和配置编号。例，panel2__GSE90063_Nfkb1 代表第 2 个组合隐藏 Nfkb1 |
| cos、mmd、rmse | Cosine logFC、MMD PCA、基因均值 RMSE，分别对应方向、群体分布和平均表达幅度 |
| same_r、win | 同检查点靶点效应差相关、A 的误差是否优于三查询公共均值，1 为胜、0 为其余 |
| var_ratio | 批内方差比 |
| nonpositive_log | 批均值加伪计数后非正的批次与基因分量数 |
| neg_cells_entries | A 查询的负预测条目总数，按细胞与基因组合计数 |

这些列回答的是不同生物学问题。MMD PCA 下降不能单独证明单靶方向恢复，RMSE 下降不能单独证明单细胞异质性恢复，same_r 不能单独证明因果机制，var_ratio 接近 1 也不能说明每种细胞都恢复正确。请结合[指标公式与证据边界](../columns.md#指标的生物学含义与证据边界)和[表格逐项说明](../columns.md#表格与数据列逐项说明)阅读。

[ranking.csv](ranking.csv) 共 57 行。directions 为方向数，pairs 为组数，delta 和 up 为相对 Base 的余弦差及上涨方向数，invalid 为配对无效组数。strict_cos 与 strict_delta 在保留组中计算。win 在汇总表为胜数。**空白表示缺失**，例如 GSE90063 的历史 FT、BB 缺完整的同检查点 B、C 查询，因此不补算 same_r 或胜数。

[曲线索引](../byloss/data/index.csv) 含首次、末次、选中步和记录数。下载 [GSE90063](../byloss/data/GSE90063_curves.zip) 或 [GSE211862](../byloss/data/GSE211862_curves.zip) 的逐轮压缩包，解压后按配置读取 CSV。step 为轮次或微调步数，train 与 val 按归档量纲保留，selected 为 1 时代表选中的检查点。共 17 种训练配置、2,448 条轨迹、336,318 个观测点。另两种输出校正共用训练轨迹。

配置编号及文献见[方法索引](../sources.md)。机器可读文件中 01 等编号有前导零，导入表格软件时请将 method 设为文本。
