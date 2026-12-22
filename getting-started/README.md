# Getting started

[`getting-started.ipynb`](getting-started.ipynb) builds a small classifier from a graph file, runs it, saves it and loads it back, then loads the published STR model `tysirai/CRNN-STR@v1` from the Hub and reads a synthetic image.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/getting-started/getting-started.ipynb)

Inputs are random tensors; no dataset is used. Runs on a CPU in about a minute, most of it the download of the model.
