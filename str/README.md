# Scene text recognition

[`browser-demo.ipynb`](browser-demo.ipynb) makes and checks what the [STR demo Space](space/) needs: the ONNX file of `tysirai/CRNN-STR@v1`, and `space/recognize.js`, the JavaScript version of the steps that the graph runs in Python before and after the network.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tysirai/examples/blob/main/str/browser-demo.ipynb)

1. The network is exported with `tysirai export` and checked on the fidelity set of the model. With tysirai 0.1.4 and PyTorch 2.16, two exports give the same file, whose SHA-256 is in `space/config.js`; the page refuses any other file.
2. `recognize.js` gives the network input of Python value for value, on random images of seven sizes: torchvision's float to 8-bit conversion, Pillow's gray conversion and its bilinear resize (with the pass order of Pillow 13). Greedy CTC decoding follows the network.
3. A word drawn on a synthetic image is read the same way by the model in Python and by the chain of the page.

The `space/` folder is the static Space [tysirai/STR-Demo](https://huggingface.co/spaces/tysirai/STR-Demo), with the model file of [tysirai/CRNN-STR-ONNX](https://huggingface.co/tysirai/CRNN-STR-ONNX): `index.html`, `app.js` (loads ONNX Runtime Web 1.31.1 from jsDelivr, pinned by its hash), `recognize.js` and `config.js`. The image chosen in the page is not uploaded. No dataset is used; the inputs are random or synthetic. Runs on a CPU in about a minute and needs Node.js, as on Colab.
