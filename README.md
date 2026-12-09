<h1 align="center">MultivariableCalculusProject</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3-3776AB" alt="Python 3" /></a>
</p>

Multivariable Calculus Project for an independent math study at Bedford High School.

`graphing.py` prompts for a formula `z = f(x, y)` in a PySimpleGUI window, plots the surface and its partial derivatives with respect to `x` and `y` as 3D Matplotlib plots over `x, y` in [-10, 10], and reports a numerical double integral over that domain.

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [PySimpleGUI](https://pypi.org/project/PySimpleGUI/), [MyGrad](https://mygrad.readthedocs.io/)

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
