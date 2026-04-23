import rasterio
import numpy as np
import matplotlib.pyplot as plt

tif_path = "dc.tif"

with rasterio.open(tif_path) as src:
    print("========== 基本信息 ==========")
    print("宽 width:", src.width)
    print("高 height:", src.height)
    print("波段数 count:", src.count)
    print("数据类型 dtype:", src.dtypes)
    
    data = src.read()

print("\n========== 数组信息 ==========")
print("data.shape =", data.shape)
print("最小值 =", np.min(data))
print("最大值 =", np.max(data))
print("均值 =", np.mean(data))

# 看第1个波段
plt.imshow(data[0], cmap="gray")
plt.title("Band 1")
plt.colorbar()
plt.show()

# 看某个像素的光谱
row, col = 100, 50
spectrum = data[:, row, col]

plt.plot(spectrum)
plt.title(f"Spectrum at ({row}, {col})")
plt.xlabel("Band")
plt.ylabel("Value")
plt.show()