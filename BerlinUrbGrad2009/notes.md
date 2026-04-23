# BerlinUrbGrad2009 数据集说明

## 数据集简介

BerlinUrbGrad2009 对应 **Berlin-Urban-Gradient dataset 2009 - An EnMAP Preparatory Flight Campaign**，技术报告版本为 `1.2`，发布于 `2016-03`。

该数据集是面向城市环境的成像光谱数据集，可用于多尺度高光谱解混、土地覆盖比例估计、回归分析和硬分类实验。数据覆盖德国柏林城市-乡村梯度区域，包含多种城市地表材料、植被、土壤和其他地物。

数据集主要包括：

- 两幅机载 HyMap 高光谱影像：`3.6 m` 和 `9 m` 空间分辨率。
- 两幅模拟 EnMAP 影像：`30 m` 空间分辨率。
- 一个影像端元光谱库。
- 详细土地覆盖参考信息，包括矢量文件和 30 m 分辨率土地覆盖分数层。

## 引用信息

报告推荐引用：

Okujeni, A.; van der Linden, S.; Hostert, P. (2016): Berlin-Urban-Gradient dataset 2009 - An EnMAP Preparatory Flight Campaign. EnMAP Flight Campaigns Technical Report, version 1.2, GFZ Data Services.

报告 DOI：

- `http://doi.org/10.2312/enmap.2016.008`

数据 DOI：

- `http://doi.org/10.5880/enmap.2016.008`

## 数据采集

HyMap 数据由 German Aerospace Centre（DLR）在 HyEurope 2009 Campaign 中采集，采集日期为 `2009-08-20`。两幅 HyMap 影像覆盖同一 Berlin urban-rural gradient 区域，但由于飞行高度不同，空间分辨率不同。

| 名称 | 时间 UTC | 飞行高度 | 飞行方向 | 太阳方位角 | 太阳天顶角 |
|---|---|---:|---:|---:|---:|
| HyMap01 | 09:44-09:50 | 2005 m AGL | 359 deg | 149.6 deg | 43.4 deg |
| HyMap02 | 10:07-10:12 | 4753 m AGL | 179 deg | 157.2 deg | 41.9 deg |

## 当前文件结构

- `EnMAP_BerlinUrbanGradient2009_2016_008.pdf`: 数据集技术报告。
- `raw/`: HyMap 和 EnMAP 影像产品，ENVI BSQ/HDR 格式。
- `gt/land_cover/`: 土地覆盖参考矢量文件和土地覆盖分数层。
- `gt/spectral_library/`: 影像端元光谱库。
- `wavelengths/`: 波长信息目录。当前波长信息主要保存在各 `.hdr` 文件中。
- `visualization/`: 可视化结果目录。

## 影像产品

所有影像产品均为 geocoded reflectance products，使用 ENVI `*.bsq` + `*.hdr` 格式，坐标系统为 `UTM Zone 33N, WGS-84`。

| 文件前缀 | 类型 | 光谱波段 | 空间分辨率 | Lines | Samples | 说明 |
|---|---|---:|---:|---:|---:|---|
| `HyMap01` | HyMap | 111 | 3.6 m | 6805 | 1830 | 原始 HyMap 高空间分辨率产品 |
| `HyMap02` | HyMap | 111 | 9.0 m | 2722 | 732 | 原始 HyMap 较低空间分辨率产品 |
| `EnMAP01` | EnMAP simulation | 111 | 30.0 m | 817 | 220 | 仅空间模拟，光谱设置对应 HyMap02 |
| `EnMAP02` | EnMAP simulation | 244 | 30.0 m | 817 | 220 | 空间和光谱均模拟的 EnMAP 产品 |

对应文件：

- `raw/HyMap01_Berlin_Urban_Gradient_2009.bsq`
- `raw/HyMap01_Berlin_Urban_Gradient_2009.hdr`
- `raw/HyMap02_Berlin_Urban_Gradient_2009.bsq`
- `raw/HyMap02_Berlin_Urban_Gradient_2009.hdr`
- `raw/EnMAP01_Berlin_Urban_Gradient_2009.bsq`
- `raw/EnMAP01_Berlin_Urban_Gradient_2009.hdr`
- `raw/EnMAP02_Berlin_Urban_Gradient_2009.bsq`
- `raw/EnMAP02_Berlin_Urban_Gradient_2009.hdr`

ENVI 头文件中的共同信息：

- `interleave = bsq`
- `data type = 4`，即 32-bit floating point。
- `byte order = 0`，即 little endian。
- `wavelength units = Micrometers`
- 反射率单位在头文件中标注为 `reflectance [%/100]`。

## 数据预处理

HyMap 预处理流程包括：

- 系统校正。
- 从 DN 转换为 at-sensor radiance。
- 使用 ATCOR4/MODTRAN4 进行大气校正，将辐亮度转换为地表反射率。
- 使用 PARGE 进行参数化几何编码。
- 移除噪声波段，最终从 128 个 HyMap 波段中保留 111 个波段。

EnMAP 模拟影像由 `9 m` 的 HyMap02 数据通过 EnMAP End-to-End Simulation Tool（EeteS）生成：

- `EnMAP01`: 只做空间尺度模拟，保留 HyMap02 的 111 个光谱波段设置。
- `EnMAP02`: 同时进行空间和光谱模拟，生成 244 个 EnMAP 波段。

## Ground Truth / 参考信息

该数据集的参考信息不是传统单波段分类标签图，而是面向城市混合像元分析的土地覆盖参考数据。

### 土地覆盖分数层

土地覆盖分数层位于：

- `gt/land_cover/LandCov_Layer_Level1_Berlin_Urban_Gradient_2009.bsq`
- `gt/land_cover/LandCov_Layer_Level1_Berlin_Urban_Gradient_2009.hdr`
- `gt/land_cover/LandCov_Layer_Level2_Berlin_Urban_Gradient_2009.bsq`
- `gt/land_cover/LandCov_Layer_Level2_Berlin_Urban_Gradient_2009.hdr`

两个分数层均为 `30 m` EnMAP 尺度，尺寸为 `817 x 220`，ENVI `bsq` 格式，`data ignore value = -99`。

Level 1 包含 4 个土地覆盖分数波段：

| Band | 类别 |
|---:|---|
| 1 | impervious |
| 2 | vegetation |
| 3 | soil |
| 4 | other |

Level 2 包含 6 个土地覆盖分数波段：

| Band | 类别 |
|---:|---|
| 1 | roof |
| 2 | pavement |
| 3 | low vegetation |
| 4 | tree |
| 5 | soil |
| 6 | other |

这些分数层表示每个 30 m EnMAP 像元内部各土地覆盖类别的比例，适合用于解混、比例估计和回归任务。

### 土地覆盖矢量参考

矢量参考文件位于 `gt/land_cover/`：

- `LandCov_Vec_Berlin_Urban_Gradient_2009.*`
- `LandCov_Vec_polygons_Berlin_Urban_Gradient_2009.*`

技术报告说明，土地覆盖参考信息基于 114 个多边形人工制作，标注体系对应 Level 1 和 Level 2。矢量文件可与 HyMap01、HyMap02 和 EnMAP 产品叠加，也可以根据实验需求重新栅格化或聚合。

## 光谱库

光谱库位于：

- `gt/spectral_library/SpecLib_Berlin_Urban_Gradient_2009.sli`
- `gt/spectral_library/SpecLib_Berlin_Urban_Gradient_2009.hdr`
- `gt/spectral_library/SpecLib_Berlin_Urban_Gradient_2009.txt`

当前光谱库包含：

| 项目 | 数值 |
|---|---:|
| 光谱数量 | 75 |
| 波段数 | 111 |
| 数据格式 | ENVI spectral library + ASCII text |

光谱库由 HyMap01 中光谱均一的 ROI 提取均值光谱得到，用于表示研究区中的人工和自然地表材料。

光谱库采用两级土地覆盖层级：

| Level 1 | Level 2 | 示例材料 |
|---|---|---|
| Impervious | Roof | red clay tile, red cement tile, bitumen, zinc, roof materials |
| Impervious | Pavement | asphalt, concrete |
| Vegetation | Low vegetation | grass, sunflower, corn, sorghum, sugarbeet, potatoes |
| Vegetation | Tree | deciduous tree, coniferous tree |
| Soil | Soil | bare soil, playground sand |
| Other | Other | red sand, railtrack, artificial turf, tartan, water |

## 使用说明

该数据集既可以用于硬分类，也可以用于城市混合像元解混和土地覆盖比例估计。使用时应注意：

- `raw/` 中是影像反射率产品，不是标签。
- `gt/land_cover/*Layer*` 是土地覆盖分数层，不是离散类别标签图。
- `gt/spectral_library/` 是端元/材料光谱库，可用于解混实验或构造训练样本。
- `EnMAP01` 和 `LandCov_Layer_*` 同为 `817 x 220`、`30 m` 尺度，更适合直接配对使用。
- `HyMap01` 和 `HyMap02` 空间分辨率更高，如需与 30 m 分数层比较，需要进行尺度转换或聚合。
- `.hdr` 文件中已经包含波长、FWHM、地图投影和数据类型等关键信息。

## 版本说明

当前 PDF 对应版本 `1.2`。该版本相对早期版本修正了空间参考错误，更新过 4 个影像产品的头文件、2 个土地覆盖参考图层的头文件，以及 reference polygons shapefile。

