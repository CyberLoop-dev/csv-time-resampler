<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,50:0f766e,100:38bdf8&height=170&section=header&text=CSV%20Time%20Resampler&fontSize=34&fontColor=ffffff&animation=fadeIn" width="100%" alt="CSV Time Resampler animated header"/>
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=900&color=38BDF8&center=true&vCenter=true&width=680&lines=Turn+irregular+samples+into+regular+time+steps" alt="Animated project tagline"/>
<p><img src="https://img.shields.io/github/license/CyberLoop-dev/csv-time-resampler"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/csv-time-resampler"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/csv-time-resampler?style=social"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/csv-time-resampler"/></p>
<img src="assets/mark.svg" width="112" alt="CSV Time Resampler project mark"/>
</div>

## 🧭 Overview
A dependency-free Python CLI that resamples a timestamped CSV value column onto a regular interval. It combines duplicate timestamps and supports linear interpolation, forward fill, and nearest-neighbor selection.

## ✨ Features
- ⏱️ Creates a regular timestamp grid from the first to last sample.
- 📈 Supports linear interpolation, forward fill, and nearest sample.
- 🧮 Averages duplicate timestamps before resampling.
- 🧾 Preserves ISO timestamps and writes a new CSV file.
- 🔒 Never edits the input file.

## 🖥️ Demo
No hosted demo is configured. Run the project locally using the steps below.

## 🚀 Quick Start
1. Install the package: `python -m pip install -e .`.
2. Run `python -m csv_time_resampler samples.csv resampled.csv --interval-minutes 15 --method linear`.
3. Choose `linear`, `ffill`, or `nearest`.

## 🧰 Tech Stack
- Python 3.10+ standard library
- csv, datetime, argparse

## 🗂️ Folder Structure
- `pyproject.toml`
- `src/csv_time_resampler/cli.py`
- `tests/`

## 🛣️ Roadmap
- Add more documented edge-case examples.
- Improve machine-readable output and small workflow integrations.

## 🤝 Contributing
Issues and pull requests are welcome. Keep sample data small and document any behavior that changes output.

## 📄 License
MIT. See [LICENSE](LICENSE).
<div align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:38bdf8,50:0f766e,100:111827&height=100&section=footer" width="100%" alt="Animated footer wave"/></div>
