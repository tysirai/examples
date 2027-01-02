// The exported network: the ONNX build of tysirai/CRNN-STR@v2 (str/browser-demo.ipynb makes one
// too), checked on the fidelity set of the model. The page refuses a file with another SHA-256.
window.DEMO = {
  model: "tysirai/CRNN-STR@v2",
  modelUrl: "https://huggingface.co/tysirai/CRNN-STR/resolve/9841a34d2a50eafbdb24a3e7c1e1cf2464f9eaa7/backends/onnx/model.onnx",
  modelSha256: "37fd42440ae8248a2a34309b24565d9c8e7752f141026f99cc8bddc46feae3aa",
  height: 32,
  width: 100,
  characters: "0123456789abcdefghijklmnopqrstuvwxyz",
};
