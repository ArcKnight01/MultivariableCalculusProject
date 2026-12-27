<h1 align="center">MultivariableCalculusProject</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3-3776AB" alt="Python 3" /></a>
</p>

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [PySimpleGUI](https://pypi.org/project/PySimpleGUI/), [MyGrad](https://mygrad.readthedocs.io/)

**Documentation:** [Project portfolio](https://www.aidanrc.com/calculus-iii-graph-project/) · [Original application screenshot](docs/images/calculus-graphing.webp)

A Python graphing application developed for an independent Calculus III course, visualizing a multivariable function and its derivatives.

## Table of Contents

- [Description](#description)
- [Software Architecture](#software-architecture)
- [Dependencies](#dependencies)
- [Installation](#installation)
- [Build](#build)
- [Usage](#usage)
- [Authors and Contributors](#authors-and-contributors)
- [References](#references)
- [License](#license)

## Description

My final project for a senior-year high school Calculus III self-study -- I proposed the curriculum and learned the material on my own for a class my school didn't offer.

A graphing program: insert a multivariable formula (e.g. z = kx^a * y^b) and it computes the partial derivatives with respect to x and y, plus the double integral.

The original program is maintained in this repository, and the project is described on my [portfolio site](https://www.aidanrc.com/calculus-iii-graph-project/).

![Original multivariable calculus graphing program screenshot](docs/images/calculus-graphing.webp)

*Original application showing the function, partial derivatives and double-integral result. Screenshot from the project portfolio.*

## Software Architecture

- **Language:** Python 3.
- **Key Libraries:** NumPy, Matplotlib, PySimpleGUI and MyGrad.
- **Runtime Orchestration:** [graphing.py](graphing.py) handles formula input, numerical calculations and graph display.

### Key Modules

- [`graphing.py`](graphing.py): GUI surface plotter, partial derivative plots, and double integral estimate.
- [`graphing.spec`](graphing.spec): PyInstaller build specification for `graphing.exe`.
- [`usaco.py`](usaco.py): Standalone stdin-driven practice script unrelated to the graphing tool.

### File Structure

<details>
<summary>Repository file structure</summary>

```text
Multivariable Calculus Coding Project/
├── graphing.py
├── graphing.spec
├── usaco.py
└── README.md
```

</details>

## Dependencies

- `numpy`, `matplotlib`, `PySimpleGUI`, `mygrad` (imported by `graphing.py`; there is no `requirements.txt`)
- PyInstaller, when building with [graphing.spec](graphing.spec).

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ArcKnight01/MultivariableCalculusProject.git
cd MultivariableCalculusProject
```

### 2. Install Python packages

```bash
pip install numpy matplotlib PySimpleGUI mygrad
```

For an optional packaged build, install PyInstaller separately. The historical dependency versions and present-day compatibility have not been established.

## Build

A PyInstaller spec is included; a prebuilt Windows executable is not present in the current tracked source tree.

```bash
pyinstaller graphing.spec
```

## Usage

### `graphing.py` — graphing application

```bash
python graphing.py
```

Enter a formula in the window (the prompt suggests the form `z=kx**ay**b`), then press Submit.

The GUI displays its graphing results in a separate window. Close the application to exit. The current source has not been executed for this documentation update.

## Authors and Contributors

- Aidan Carrier, Bedford High School class of 2022

## References

- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)
- [MyGrad](https://mygrad.readthedocs.io/)
- [PySimpleGUI](https://pypi.org/project/PySimpleGUI/)
- [PyInstaller](https://pyinstaller.org/)

## License

No project-level license is specified in this repository.
