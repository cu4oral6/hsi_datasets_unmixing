# Washington DC Mall Hyperspectral Dataset

## Layout

- `raw/dc.tif`: original hyperspectral image cube.
- `raw/Hyperspectral_project.pdf`: original project instructions.
- `raw/Hyperspectral_project.doc`: original project instructions in Word format.
- `raw/readdata.py`: original sample reader script.
- `gt/dctest.project`: original MultiSpec project file containing test fields.
- `gt/dctest_sparse_test_labels.tif`: sparse test-label raster parsed from `dctest.project`.
- `gt/dctest_sparse_test_labels.npy`: NumPy copy of the sparse test-label raster.
- `gt/dctest_sparse_test_labels_summary.json`: parsed class statistics.
- `gt/class_names.txt`: label id to class-name mapping.
- `wavelengths/hydice_dc_wavelengths.txt`: wavelength list copied from the source `wavelength.txt`.
- `visualization/dc_false_color_rgb_bands_60_27_17.png`: false-color preview using bands 60, 27, and 17.
- `visualization/dctest_sparse_test_labels.png`: preview of the sparse test labels.

## Image

- Shape: `1280 x 307` pixels.
- Bands: `191`.
- Data type: `int16`.
- The source documentation describes the sensor as collecting 210 bands, with atmospheric absorption bands removed, leaving 191 bands in this file.

## Labels

This dataset folder does not contain a full pixel-level ground-truth map. The available label information comes from `dctest.project`, which contains test fields for accuracy evaluation.

The generated sparse labels use this convention:

- `0`: unlabeled
- `1`: Roof
- `2`: Street
- `3`: Path
- `4`: Grass
- `5`: Trees
- `6`: Water
- `7`: Shadow

Coordinates in `dctest.project` were treated as 1-based inclusive MultiSpec row/column coordinates and converted to 0-based NumPy indexing.

Parsed test-label pixel counts:

| ID | Class | Fields | Pixels |
|---:|---|---:|---:|
| 1 | Roof | 38 | 3834 |
| 2 | Street | 4 | 416 |
| 3 | Path | 5 | 175 |
| 4 | Grass | 3 | 1928 |
| 5 | Trees | 3 | 405 |
| 6 | Water | 3 | 1224 |
| 7 | Shadow | 4 | 97 |

