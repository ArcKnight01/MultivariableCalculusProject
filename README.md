<h1 align="center">MultivariableCalculusProject</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3-3776AB" alt="Python 3" /></a>
</p>

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [PySimpleGUI](https://pypi.org/project/PySimpleGUI/), [MyGrad](https://mygrad.readthedocs.io/)

## Table of Contents

- [Installation](#installation)
- [Build](#build)
- [Usage](#usage)
- [Dependencies](#dependencies)
- [File Structure](#file-structure)
- [Key Files](#key-files)
- [Authors and Contributors](#authors-and-contributors)

My final project for a senior-year high school Calculus III self-study -- I proposed the curriculum and learned the material on my own for a class my school didn't offer.

A graphing program: insert a multivariable formula (e.g. z = kx^a * y^b) and it computes the partial derivatives with respect to x and y, plus the double integral.

Note: this repo currently holds the project scaffold; the program itself is described on my portfolio site.

## Installation

```bash
pip install numpy matplotlib PySimpleGUI mygrad
```

## Build

A PyInstaller spec is included; a prebuilt Windows executable is in `dist/graphing.exe`.

```bash
pyinstaller graphing.spec
```

## Usage

```bash
python graphing.py
```

Enter a formula in the window (the prompt suggests the form `z=kx**ay**b`), then press Submit.

## Dependencies

- `numpy`, `matplotlib`, `PySimpleGUI`, `mygrad` (imported by `graphing.py`; there is no `requirements.txt`)

## File Structure

```text
Multivariable Calculus Coding Project/
├── build/
│   └── graphing/
├── dist/
│   ├── graphing - Shortcut.lnk
│   └── graphing.exe
├── graphing.py
├── graphing.spec
├── usaco.py
└── README.md
```

## Key Files

- [`graphing.py`](graphing.py): GUI surface plotter, partial derivative plots, and double integral estimate.
- [`graphing.spec`](graphing.spec): PyInstaller build specification for `graphing.exe`.
- [`usaco.py`](usaco.py): Standalone stdin-driven practice script unrelated to the graphing tool.

## Authors and Contributors

- Aidan Carrier, Bedford High School class of 2022

## Notes

- The README from before the coding-standards reformat is kept as [`README_OLD.md`](README_OLD.md).
