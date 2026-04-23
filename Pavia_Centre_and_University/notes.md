# Pavia Centre and University 数据集说明

## 数据集简介

Pavia Centre 和 Pavia University 是由 ROSIS 传感器在意大利北部 Pavia 地区飞行采集的两幅高光谱场景。数据由意大利 Pavia University 的 Telecommunications and Remote Sensing Laboratory 提供，常用于高光谱分类研究。

两幅图像的空间分辨率约为 `1.3 m`。部分像素没有有效信息，通常在分析前需要丢弃或作为背景处理；在可视化图中，这些无效区域通常表现为较宽的黑色条带。

## 当前文件结构

- `raw/Pavia.mat`: Pavia Centre 场景数据。
- `gt/Pavia_gt.mat`: Pavia Centre 场景 Ground Truth。
- `raw/PaviaU.mat`: Pavia University 场景数据。
- `gt/PaviaU_gt.mat`: Pavia University 场景 Ground Truth。
- `wavelengths/`: 波长信息目录。
- `visualization/`: 可视化结果目录。

## Pavia Centre

原始说明中，Pavia Centre 场景为 `1096 x 1096` 像素，包含 `102` 个光谱波段。当前目录中的 `raw/Pavia.mat` 是常见发布版本，实际数组尺寸为 `1096 x 715 x 102`。

### 数据文件

`raw/Pavia.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `pavia` | `1096 x 715 x 102` | Pavia Centre 高光谱图像 |

### GT 文件

`gt/Pavia_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `pavia_gt` | `1096 x 715` | Pavia Centre 分类标签图 |

标签值 `0` 表示背景或未标注像素，`1-9` 表示 9 个地物类别。

当前文件中的类别和像素数如下：

| ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 635488 |
| 1 | Water（水体） | 65971 |
| 2 | Trees（树木） | 7598 |
| 3 | Asphalt（沥青） | 3090 |
| 4 | Self-Blocking Bricks（自锁砖） | 2685 |
| 5 | Bitumen（沥青毡/沥青材料） | 6584 |
| 6 | Tiles（瓦片） | 9248 |
| 7 | Shadows（阴影） | 7287 |
| 8 | Meadows（草地） | 42826 |
| 9 | Bare Soil（裸土） | 2863 |

## Pavia University

原始说明中，Pavia University 场景为 `610 x 610` 像素，包含 `103` 个光谱波段。当前目录中的 `raw/PaviaU.mat` 是常见发布版本，实际数组尺寸为 `610 x 340 x 103`。

### 数据文件

`raw/PaviaU.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `paviaU` | `610 x 340 x 103` | Pavia University 高光谱图像 |

### GT 文件

`gt/PaviaU_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `paviaU_gt` | `610 x 340` | Pavia University 分类标签图 |

标签值 `0` 表示背景或未标注像素，`1-9` 表示 9 个地物类别。

当前文件中的类别和像素数如下：

| ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 164624 |
| 1 | Asphalt（沥青） | 6631 |
| 2 | Meadows（草地） | 18649 |
| 3 | Gravel（碎石） | 2099 |
| 4 | Trees（树木） | 3064 |
| 5 | Painted Metal Sheets（彩绘金属板） | 1345 |
| 6 | Bare Soil（裸土） | 5029 |
| 7 | Bitumen（沥青毡/沥青材料） | 1330 |
| 8 | Self-Blocking Bricks（自锁砖） | 3682 |
| 9 | Shadows（阴影） | 947 |

## 使用说明

这两个场景是分类数据集，不是解混丰度数据集。GT 文件提供的是离散类别标签图，而不是端元光谱或丰度矩阵。

使用时通常需要：

- 将 `0` 类作为背景或未标注区域排除。
- 只在 `gt > 0` 的像素上计算分类精度。
- 注意当前 `.mat` 文件的实际尺寸，而不是只依赖原始场景描述中的完整尺寸。

## 原始发布文件说明

原始网站通常提供以下文件：

- Pavia Centre Part 1
- Pavia Centre Part 2
- Pavia Centre Ground Truth
- Pavia University
- Pavia University Ground Truth

