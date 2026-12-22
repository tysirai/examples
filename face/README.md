# Face detection

[`face.ipynb`](face.ipynb) runs four published face detectors (YuNet, RetinaFace MobileNet-0.25, CenterFace, UltraLight RFB-640) on one image that holds the same face at five sizes (240 to 45 pixels) and five rotations (0 to 180 degrees). It counts the faces each detector finds, the boxes it gives and its time on the CPU, draws the boxes and landmarks, and ends with the commands that evaluate the detectors on WIDER FACE.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/face/face.ipynb)

The image is built at run time from the astronaut image of scikit-image, a public-domain NASA portrait; no image is stored here and no dataset is used. Ten copies of one face are a toy, not a benchmark. Runs on a CPU; the first run downloads the four models.

Results on WIDER FACE: [Face Detection Leaderboard](https://huggingface.co/spaces/tysirai/Face-Detection-Leaderboard).
