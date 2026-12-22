# Medical visual question answering

[`medvqa.ipynb`](medvqa.ipynb) asks three questions about one public chest radiograph to Qwen3-VL-2B (Apache-2.0), the smallest of the five published medical VQA models, on a CPU, and prints its answers, whether each came out clean, and the time per question. It ends with the commands that evaluate the five VLMs on VQA-RAD and SLAKE.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/medvqa/medvqa.ipynb)

The radiograph is [Chest Xray PA 3-8-2010.png](https://commons.wikimedia.org/wiki/File:Chest_Xray_PA_3-8-2010.png) from Wikimedia Commons (Stillwaterising, CC0), downloaded at run time, checked against its SHA-256 and shrunk to 448 pixels wide to keep the CPU time to seconds per question; no image is stored here and no dataset is used. This is a software example, not a medical tool: its answers are not a diagnosis. The first run downloads about 4.3 GB of weights; then it runs on a CPU in two to three minutes.

Results on the test sets: [Medical VQA Leaderboard](https://huggingface.co/spaces/tysirai/Medical-VQA-Leaderboard).
