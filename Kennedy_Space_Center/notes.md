# Kennedy Space Center 数据集说明

## 数据集简介

Kennedy Space Center（KSC）数据集由 NASA AVIRIS（Airborne Visible/Infrared Imaging Spectrometer）传感器于 `1996-03-23` 在美国佛罗里达州 Kennedy Space Center 上空采集。

AVIRIS 原始数据包含 `224` 个波段，每个波段宽度约为 `10 nm`，中心波长范围约为 `400 nm` 到 `2500 nm`。该数据从约 `20 km` 高度采集，空间分辨率约为 `18 m`。

在移除水吸收波段和低信噪比波段后，当前常用版本保留 `176` 个波段用于分析。

训练/参考样本来自 KSC 提供的彩色红外航空照片、Landsat Thematic Mapper（TM）影像及其派生土地覆盖图。该区域的植被类型光谱特征相似，因此分类难度较高。KSC 数据集中共定义了 `13` 个土地覆盖类别。

## 当前文件结构

- `raw/KSC.mat`: KSC 高光谱图像，包含 `176` 个波段。
- `gt/KSC_gt.mat`: KSC Ground Truth 分类标签图。
- `wavelengths/`: 波长信息目录。
- `visualization/image.png`: 数据集预览图。

## 数据文件

`raw/KSC.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `KSC` | `512 x 614 x 176` | KSC 高光谱图像 |

## GT 文件

`gt/KSC_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `KSC_gt` | `512 x 614` | KSC 分类标签图 |

标签值 `0` 表示背景或未标注像素，`1-13` 表示 13 个土地覆盖类别。

当前文件中的类别和像素数如下：

| ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 309157 |
| 1 | Scrub | 761 |
| 2 | Willow swamp | 243 |
| 3 | Cabbage palm hammock | 256 |
| 4 | Cabbage palm / Oak hammock | 252 |
| 5 | Slash pine | 161 |
| 6 | Oak / Broadleaf hammock | 229 |
| 7 | Hardwood swamp | 105 |
| 8 | Graminoid marsh | 431 |
| 9 | Spartina marsh | 520 |
| 10 | Cattail marsh | 404 |
| 11 | Salt marsh | 419 |
| 12 | Mud flats | 503 |
| 13 | Water | 927 |

## 使用说明

KSC 是分类数据集，GT 文件提供的是离散类别标签图，不是端元光谱或丰度矩阵。

使用时通常需要：

- 将 `0` 类作为背景或未标注区域排除。
- 只在 `KSC_gt > 0` 的像素上计算分类精度。
- 注意该数据中很多植被类别光谱相似，类别间区分难度较高。

## 原始发布文件说明

原始数据通常描述为：

- 原始 AVIRIS 数据：`224` 个波段。
- 分析常用版本：移除水吸收和低信噪比波段后保留 `176` 个波段。
- Ground Truth：13 类土地覆盖标签。

