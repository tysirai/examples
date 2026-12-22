# Facial age estimation

[`age.ipynb`](age.ipynb) builds a stack of published components (a face detector, `face.KeepOne@1`, `face.Align5@1` and an age model) with `tysirai.build`, and runs it with two detectors (YuNet, RetinaFace) and two age models: MiVOLO v2 (age in years, CC BY-NC 4.0) and a FairFace ViT (9 age groups, Apache-2.0). It ends with the commands that evaluate the age models on the real datasets.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/age/age.ipynb)

The input is the astronaut image of scikit-image, a public-domain NASA portrait loaded at run time; no image is stored here and no dataset is used. An age model estimates the age a face looks; the notebook is an illustration, not a tool to judge people. Runs on a CPU; the first run downloads the four models.

Results on the datasets: [Facial Age Estimation Leaderboard](https://huggingface.co/spaces/tysirai/Facial-Age-Estimation-Leaderboard).
