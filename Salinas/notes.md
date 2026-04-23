# Salinas 数据集说明

## 数据集简介

Salinas 场景由 AVIRIS 传感器在美国加利福尼亚州 Salinas Valley 采集。原始 AVIRIS 数据包含 `224` 个光谱波段，空间分辨率约为 `3.7 m`。该区域主要包含蔬菜地、裸土和葡萄园等地物。

和 Indian Pines 类似，常用的 corrected 版本会移除水吸收波段。Salinas 中通常移除以下 20 个波段：

- `108-112`
- `154-167`
- `224`

移除后保留 `204` 个波段。

## 当前文件结构

- `raw/Salinas_corrected.mat`: Salinas corrected 数据，包含 `204` 个波段。
- `gt/Salinas_gt.mat`: Salinas Ground Truth 分类标签图。
- `raw/SalinasA_corrected.mat`: Salinas-A corrected 子场景数据，包含 `204` 个波段。
- `gt/SalinasA_gt.mat`: Salinas-A Ground Truth 分类标签图。
- `wavelengths/`: 波长信息目录。
- `visualization/`: 可视化结果目录。

## Salinas 场景

Salinas 完整场景大小为 `512 x 217` 像素，GT 包含 16 个类别。

### 数据文件

`raw/Salinas_corrected.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `salinas_corrected` | `512 x 217 x 204` | Salinas corrected 高光谱图像 |

### GT 文件

`gt/Salinas_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `salinas_gt` | `512 x 217` | Salinas 分类标签图 |

标签值 `0` 表示背景或未标注像素，`1-16` 表示 16 个地物类别。

当前文件中的类别和像素数如下：

| ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 56975 |
| 1 | Brocoli_green_weeds_1 | 2009 |
| 2 | Brocoli_green_weeds_2 | 3726 |
| 3 | Fallow | 1976 |
| 4 | Fallow_rough_plow | 1394 |
| 5 | Fallow_smooth | 2678 |
| 6 | Stubble | 3959 |
| 7 | Celery | 3579 |
| 8 | Grapes_untrained | 11271 |
| 9 | Soil_vinyard_develop | 6203 |
| 10 | Corn_senesced_green_weeds | 3278 |
| 11 | Lettuce_romaine_4wk | 1068 |
| 12 | Lettuce_romaine_5wk | 1927 |
| 13 | Lettuce_romaine_6wk | 916 |
| 14 | Lettuce_romaine_7wk | 1070 |
| 15 | Vinyard_untrained | 7268 |
| 16 | Vinyard_vertical_trellis | 1807 |

## Salinas-A 子场景

Salinas-A 是从 Salinas 场景中截取的小区域，位置通常描述为 `[samples, lines] = [591-676, 158-240]`。该子场景包含 `86 x 83` 个像素；当前 Matlab 数组按行列存储为 `83 x 86`。

Salinas-A 包含 6 个类别，分别来自完整 Salinas 的部分类别。

### 数据文件

`raw/SalinasA_corrected.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `salinasA_corrected` | `83 x 86 x 204` | Salinas-A corrected 高光谱图像 |

### GT 文件

`gt/SalinasA_gt.mat` 中主要变量如下：

| 变量 | 形状 | 说明 |
|---|---:|---|
| `salinasA_gt` | `83 x 86` | Salinas-A 分类标签图 |

注意：当前 `SalinasA_gt.mat` 保留的是完整 Salinas 的原始类别编号，因此标签不是连续的 `1-6`，而是 `1`、`10`、`11`、`12`、`13`、`14`。

当前文件中的类别和像素数如下：

| 原始 ID | 类别 | 像素数 |
|---:|---|---:|
| 0 | Background / Unlabeled | 1790 |
| 1 | Brocoli_green_weeds_1 | 391 |
| 10 | Corn_senesced_green_weeds | 1343 |
| 11 | Lettuce_romaine_4wk | 616 |
| 12 | Lettuce_romaine_5wk | 1525 |
| 13 | Lettuce_romaine_6wk | 674 |
| 14 | Lettuce_romaine_7wk | 799 |

如果算法需要连续标签，可以将 Salinas-A 的有效类别重映射为：

| 新 ID | 原始 ID | 类别 |
|---:|---:|---|
| 1 | 1 | Brocoli_green_weeds_1 |
| 2 | 10 | Corn_senesced_green_weeds |
| 3 | 11 | Lettuce_romaine_4wk |
| 4 | 12 | Lettuce_romaine_5wk |
| 5 | 13 | Lettuce_romaine_6wk |
| 6 | 14 | Lettuce_romaine_7wk |

## 使用说明

Salinas 和 Salinas-A 都是分类数据集，GT 文件提供的是离散类别标签图，不是端元光谱或丰度矩阵。

使用时通常需要：

- 将 `0` 类作为背景或未标注区域排除。
- 只在 `gt > 0` 的像素上计算分类精度。
- 对 Salinas-A 注意是否需要把原始类别编号重映射为连续的 `1-6`。

## 原始发布文件说明

原始网站通常提供以下文件：

- Salinas: 原始辐射数据。
- Corrected Salinas: 移除水吸收波段后的 corrected 数据。
- Salinas Ground Truth。
- Salinas-A: Salinas 子场景。
- Corrected Salinas-A: 移除水吸收波段后的 corrected 子场景数据。
- Salinas-A Ground Truth。

