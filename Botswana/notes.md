# Botswana 数据集说明

## 数据集简介

Botswana 数据集由 NASA EO-1 卫星在 `2001-2004` 年间对 Botswana 的 Okavango Delta 区域采集。其中当前常用研究数据获取于 `2001-05-31`。

EO-1 搭载的 Hyperion 传感器以约 `30 m` 的空间分辨率采集数据，覆盖约 `7.7 km` 宽的条带。原始数据包含 `242` 个波段，覆盖 `400 nm` 到 `2500 nm` 的光谱范围，光谱窗口约为 `10 nm`。

数据预处理由 UT Center for Space Research 完成，主要用于减弱坏探测器、探测器间定标误差和间歇性异常的影响。未定标、噪声较强以及覆盖水吸收区域的波段被移除后，保留 `145` 个候选特征波段：

- `10-55`
- `82-97`
- `102-119`
- `134-164`
- `187-220`

该数据包含 Okavango Delta 远端区域的季节性沼泽、偶发性沼泽和较干燥林地中的土地覆盖类型，共 `14` 个类别。

## 当前文件结构

- `raw/Botswana.mat`: Botswana 高光谱图像，包含 `145` 个波段。
- `gt/Botswana_gt.mat`: Botswana Ground Truth 分类标签图。
- `wavelengths/`: 波长信息目录。
- `visualization/image.png`: 数据集预览图。

## 数据文件

`raw/Botswana.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `Botswana` | `1476 x 256 x 145` | Botswana 高光谱图像 |

## GT 文件

`gt/Botswana_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `Botswana_gt` | `1476 x 256` | Botswana 分类标签图 |

标签值 `0` 表示背景或未标注像素，`1-14` 表示 14 个土地覆盖类别。

当前文件中的类别和像素数如下：

| ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 374608 |
| 1 | Water | 270 |
| 2 | Hippo grass | 101 |
| 3 | Floodplain grasses 1 | 251 |
| 4 | Floodplain grasses 2 | 215 |
| 5 | Reeds | 269 |
| 6 | Riparian | 269 |
| 7 | Firescar | 259 |
| 8 | Island interior | 203 |
| 9 | Acacia woodlands | 314 |
| 10 | Acacia shrublands | 248 |
| 11 | Acacia grasslands | 305 |
| 12 | Short mopane | 181 |
| 13 | Mixed mopane | 268 |
| 14 | Exposed soils | 95 |

## 使用说明

Botswana 是分类数据集，GT 文件提供的是离散类别标签图，不是端元光谱或丰度矩阵。

使用时通常需要：

- 将 `0` 类作为背景或未标注区域排除。
- 只在 `Botswana_gt > 0` 的像素上计算分类精度。
- 注意该数据类别样本较少，总标注像素为 `3248`，类别分布不均衡。
- 由于沼泽、草地和林地类别之间光谱相似，分类难度较高。

## 原始发布文件说明

原始数据通常描述为：

- 原始 Hyperion 数据：`242` 个波段。
- 分析常用版本：移除未定标、噪声和水吸收波段后保留 `145` 个波段。
- Ground Truth：14 类土地覆盖标签。

