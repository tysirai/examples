# Histopathology

[`histo.ipynb`](histo.ipynb) cuts an image of colon tissue into four patches and classifies them with three published models: TIAToolbox ResNet-18 and ResNet-50 trained on NCT-CRC-HE (CC BY 4.0) and QuiltNet zero-shot (MIT), each into the nine tissue classes of NCT-CRC-HE. The image is stained differently from the training data of the models, and the notebook shows what this stain shift does. It ends with the commands that evaluate the models, and Midnight-12k, on the official test set.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/histo/histo.ipynb)

The image is the immunohistochemistry image of scikit-image (colonic glands, DAB and hematoxylin, no known copyright restrictions), loaded at run time; no image is stored here and no dataset is used. This is a software example, not a medical tool: its outputs are not a diagnosis. Runs on a CPU; the first run downloads the three models.

Results on the test set: [Histopathology Leaderboard](https://huggingface.co/spaces/tysirai/Histopathology-Leaderboard).
