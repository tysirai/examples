# Scene text recognition

Two notebooks: five published models on rendered words, and one model in the browser.

## Five models on rendered words

[`str.ipynb`](str.ipynb) reads rendered words with five published STR models (CRNN, TPS-ResNet-BiLSTM-Attn, ASTER, ABINet, PARSeq), clean and under four degradations (blur, rotation, low contrast, noise), and counts the words each model reads correctly. It ends with the commands that evaluate the same models on the real benchmark; the results are on the [Scene Text Recognition Leaderboard](https://huggingface.co/spaces/tysirai/STR-Leaderboard).

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/str/str.ipynb)

Inputs are words drawn at run time with the font bundled with Pillow; no dataset image is used or stored. Runs on a CPU; the first run downloads the five models.

## In the browser

[`browser-demo.ipynb`](browser-demo.ipynb) makes and checks what the [STR demo Space](space/) needs: the ONNX file of `tysirai/CRNN-STR@v2`, and `space/recognize.js`, the JavaScript version of the steps that the graph runs in Python before and after the network.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/str/browser-demo.ipynb)

1. The network is exported with `tysirai export` and checked on the fidelity set of the model. With tysirai 0.1.4 and PyTorch 2.16, two exports give the same file, whose SHA-256 is in `space/config.js`; the page refuses any other file.
2. `recognize.js` gives the network input of Python value for value, on random images of seven sizes: torchvision's float to 8-bit conversion, Pillow's gray conversion and its bilinear resize (with the pass order of Pillow 13). Greedy CTC decoding follows the network.
3. A word drawn on a synthetic image is read the same way by the model in Python and by the chain of the page.

The `space/` folder is the static Space [tysirai/STR-Demo](https://huggingface.co/spaces/tysirai/STR-Demo), with the model file of [tysirai/CRNN-STR](https://huggingface.co/tysirai/CRNN-STR) (`backends/onnx/model.onnx`, version 2): `index.html`, `app.js` (loads ONNX Runtime Web 1.31.1 from jsDelivr, pinned by its hash), `recognize.js` and `config.js`. The image chosen in the page is not uploaded. No dataset is used; the inputs are random or synthetic. Runs on a CPU in about a minute and needs Node.js, as on Colab.
