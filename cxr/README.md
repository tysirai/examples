# Chest X-ray classification

[`cxr.ipynb`](cxr.ipynb) runs four published chest X-ray classifiers on one public radiograph and prints their probabilities for the 14 findings of NIH ChestX-ray14: three TorchXRayVision models (DenseNet-121 NIH, DenseNet-121 All, ResNet-50 512; CC BY 4.0), which the notebook rebuilds from the original files of their authors with `tysirai models rebuild`, and BiomedCLIP zero-shot (MIT). It ends with the commands that evaluate the models on the official test split.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/cxr/cxr.ipynb)

The radiograph is [Chest Xray PA 3-8-2010.png](https://commons.wikimedia.org/wiki/File:Chest_Xray_PA_3-8-2010.png) from Wikimedia Commons (Stillwaterising, CC0), downloaded at run time and checked against its SHA-256; no image is stored here and no dataset is used. This is a software example, not a medical tool: its outputs are not a diagnosis. Runs on a CPU; the first run downloads about 500 MB of weights (150 MB of TorchXRayVision files, 345 MB of BiomedCLIP).

Results on the test set: [Chest X-ray Leaderboard](https://huggingface.co/spaces/tysirai/Chest-X-ray-Leaderboard).
