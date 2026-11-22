# Installation

## Prerequisites

- Python >= 3.12
- conda

## From Source

The initialized repository is the only current distribution source. From its root, run the following commands. First, they isolate the dependencies with Conda. Then they register Daedala in editable mode.

```sh
conda env create -f environment.yml
conda activate daedala
python -m pip install -e .
```
