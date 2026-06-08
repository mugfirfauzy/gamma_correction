# Gamma Correction Grade Calculator

A Python tool that applies gamma correction to normalize student grades to a target range.

## How It Works

Gamma correction maps raw class scores to a desired grade range using the formula:

```
y = y_min + (y_max - y_min) * ((x - x_min) / (x_max - x_min)) ^ gamma
```

Where:
- `x` = student's raw score
- `x_min`, `x_max` = lowest and highest scores in the class
- `y_min`, `y_max` = target grade range (e.g. 75–100)
- `gamma` = correction factor

### Gamma Values

| Gamma | Effect |
|-------|--------|
| < 1.0 | Boosts lower scores more (compression at the top) |
| 1.0 | Linear mapping (no correction) |
| > 1.0 | Spreads out higher scores more (compression at the bottom) |

## Usage

```bash
python gamma_correction_grade.py
```

Then enter the parameters when prompted:
1. **Gamma** — correction factor (e.g. 0.75)
2. **Nilai terendah kelas** — lowest score in the class
3. **Nilai tertinggi kelas** — highest score in the class
4. **Target nilai minimum** — desired minimum grade (e.g. 75)
5. **Target nilai maksimum** — desired maximum grade (e.g. 100)

After that, enter student scores one by one. Press **Enter** on an empty line to finish.

## Example

```
Gamma (contoh 0.75)            : 0.75
Nilai terendah kelas           : 40
Nilai tertinggi kelas          : 90
Target nilai minimum (75)      : 75
Target nilai maksimum (100)    : 100

Nilai siswa : 40
 -> Posisi dalam kelas : 0.0000
 -> Nilai hasil        : 75.00
Nilai siswa : 90
 -> Posisi dalam kelas : 1.0000
 -> Nilai hasil        : 100.00
Nilai siswa : 65
 -> Posisi dalam kelas : 0.5000
 -> Nilai hasil        : 92.07
```

## Web GUI (Streamlit)

A browser-based GUI is available via Streamlit.

### Setup

```bash
pip install streamlit pandas numpy matplotlib
```

### Run

```bash
streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

### Features

- Sidebar to adjust gamma, score range, and target grades
- Text area to input multiple student scores at once
- Results table with raw scores, positions, and corrected grades
- Bar chart comparing raw vs corrected scores
- Gamma correction curve visualization

## CLI Version

```bash
python gamma_correction_grade.py
```

## Requirements

- Python 3.x
- streamlit
- pandas
- numpy
- matplotlib
