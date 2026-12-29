<img alt="TysirAI logo" src="https://raw.githubusercontent.com/tysirai/.github/main/profile/logo.svg" width="72">

# TysirAI examples

Notebooks, scripts and demos for [TysirAI](https://github.com/tysirai/tysirai). Each folder is one topic and runs against a pinned release of `tysirai` from PyPI, using the public API only.

| Folder | What it shows |
|---|---|
| [`getting-started/`](getting-started/) | Build a model from a graph file, run it, save and reload it; load a published model from the Hub |
| [`str/`](str/) | Read rendered words with five published STR models under four degradations, and the commands of the real benchmark; scene text recognition in the browser: export `tysirai/CRNN-STR@v1` to ONNX and check the JavaScript of the demo Space against the Python steps |
| [`age/`](age/) | Build a face and age stack from published components with `tysirai.build`; swap its detector and its age model |
| [`face/`](face/) | Four published face detectors on one face at five sizes and five rotations: faces found, boxes, CPU time; the commands of WIDER FACE |
| [`cxr/`](cxr/) | Rebuild three TorchXRayVision models from their original files, then compare four chest X-ray classifiers on one public radiograph; the commands of the NIH ChestX-ray14 test set |
| [`histo/`](histo/) | Three published tissue classifiers on patches of colon tissue, and what a stain shift does to them; the commands of the NCT-CRC-HE test set |
| [`medvqa/`](medvqa/) | Ask a published vision-language model questions about a public chest radiograph on a CPU; the commands of VQA-RAD and SLAKE |
| [`samples/`](samples/) | The sample inputs of the model pages on Hugging Face, with the source, author, license and SHA-256 of each file |
| [`plugin/`](plugin/) | A template plugin package: your own node, task, label reader, metric, dataset card and protocol; training with your own loss in a PyTorch loop, then `tysirai evaluate` |

## Run

Open a notebook in Jupyter or Colab and run its first cell, which installs the pinned release. Every notebook runs on a CPU.

## Rules

1. One folder per topic, with a `README.md` and one or two notebooks or scripts.
2. The first cell installs `tysirai==<version>`. After each release on PyPI, a pull request moves every pin to it (step 5 of [Releasing](https://github.com/tysirai/tysirai/blob/main/CONTRIBUTING.md#releasing)).
3. Notebooks are committed without outputs (`nbstripout` in pre-commit). Demo videos and their logs go in `demo/` of the folder of their topic and are linked from its README. A file over 50 MB (GitHub warns at 50 MB and refuses 100 MB) is attached to a release of this repository instead, and linked the same way. A release asset must be under 2 GiB: a longer video is cut into parts or encoded smaller.
4. No images or records of a dataset in this repository. Inputs are synthetic or come from public samples with a license that allows it, named in the README of the folder. The files in `samples/` are in the public domain, CC0 or CC BY; each one keeps the license named there.
5. CI runs every notebook on a CPU for each pull request and every week, so an example broken by a new release is found.

Contributions follow the [organization guide](https://github.com/tysirai/.github/blob/main/CONTRIBUTING.md). Code is released under the Apache License 2.0.
