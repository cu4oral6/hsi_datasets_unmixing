# Cuprite 数据集说明

## 数据集简介

Cuprite 数据集来自 NASA AVIRIS 数据，覆盖美国内华达州拉斯维加斯附近的 Cuprite 矿区，是高光谱解混研究中最常用的基准数据集之一。

该数据对应 AVIRIS 反射率文件 `f970619t01p02_r02_sc03.a.rfl`。原始数据包含 `224` 个通道，波长范围约为 `370 nm` 到 `2480 nm`。

常见预处理会移除噪声通道和水吸收通道：

- 噪声通道：`1-2`、`221-224`
- 水吸收通道：`104-113`、`148-167`

移除后保留 `188` 个通道。当前使用区域大小为 `250 x 190` 像素，共 `47500` 个像素。

## 当前文件结构

- `raw/CupriteS1_R188.mat`: Matlab 格式数据文件，包含预处理后的 `188` 个通道。
- `gt/groundTruth_Cuprite_nEnd12.mat`: 12 端元版本的 Ground Truth，包含端元光谱，不包含丰度图。
- `wavelengths/`: 波长信息目录。
- `visualization/`: 可视化结果目录，包含端元矿物图和整体预览图。

## 数据文件

`raw/CupriteS1_R188.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `Y` | `188 x 47500` | 高光谱数据矩阵，`47500 = 250 x 190` |
| `SlectBands` | `188 x 1` | 从原始 224 个通道中保留下来的波段索引 |
| `nRow` | `1 x 1` | 图像行数，值为 `250` |
| `nCol` | `1 x 1` | 图像列数，值为 `190` |
| `nBand` | `1 x 1` | 当前数据波段数，值为 `188` |

## Ground Truth

`gt/groundTruth_Cuprite_nEnd12.mat` 是 12 端元版本的 Ground Truth。该文件只包含真实端元光谱，不包含真实丰度图。

主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `M` | `224 x 12` | 12 个端元在原始 224 个波段上的光谱 |
| `waveLength` | `1 x 224` | 原始 224 个波段的波长信息，单位通常为微米 |
| `slctBnds` | `1 x 188` | 保留下来的 188 个波段索引 |
| `cood` | `12 x 1` | 端元相关坐标信息 |
| `nEnd` | `1 x 1` | 端元数量，值为 `12` |

如果实验使用 `raw/CupriteS1_R188.mat` 中的 188 波段数据，端元光谱通常也应按 `slctBnds` 从 `M` 中取出对应的 188 个波段后再使用。

## 端元类别

该区域原本包含约 14 类矿物。由于相似矿物之间存在细微差异，常用版本将端元数量合并为 12 类：

| ID | 端元 |
|---:|---|
| 1 | Alunite |
| 2 | Andradite |
| 3 | Buddingtonite |
| 4 | Dumortierite |
| 5 | Kaolinite1 |
| 6 | Kaolinite2 |
| 7 | Muscovite |
| 8 | Montmorillonite |
| 9 | Nontronite |
| 10 | Pyrope |
| 11 | Sphene |
| 12 | Chalcedony |

## 可视化文件

`visualization/` 目录中包含 12 个矿物端元的可视化图片，以及整体预览图：

- `#1 Alunite_m.jpg`
- `#2 Andradite_m.jpg`
- `#3 Buddingtonite_m.jpg`
- `#4 Dumortierite_m.jpg`
- `#5 Kaolinite_1_m.jpg`
- `#6 Kaolinite_2_m.jpg`
- `#7 Muscovite_m.jpg`
- `#8 Montmorillonite_m.jpg`
- `#9 Nontronite_m.jpg`
- `#10 Pyrope_m.jpg`
- `#11 Sphene_m.jpg`
- `#12 Chalcedony_m.jpg`
- `Cuprite_nEnd12_2.png`

这些图片主要用于查看端元和区域可视化，不是额外的 GT 数据。

## 原始发布文件说明

原始网站通常提供以下文件：

- `Cuprite_S1_F224.zip`: ENVI 格式数据，包含完整 224 个通道。
- `Cuprite_S1_R188.zip`: ENVI 格式数据，包含预处理后的 188 个通道。
- `Cuprite_S1_F224.mat`: Matlab 格式数据，包含完整 224 个通道。
- `Cuprite_S1_R188.mat`: Matlab 格式数据，包含预处理后的 188 个通道。
- Ground Truth: 只包含真实端元光谱，不包含真实丰度图。

