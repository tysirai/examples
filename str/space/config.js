// The exported network: tysirai export tysirai/CRNN-STR@v1, with tysirai 0.1.4 and PyTorch 2.16
// (str/browser-demo.ipynb), checked on the fidelity set of the model. The page refuses a file
// with another SHA-256.
window.DEMO = {
  model: "tysirai/CRNN-STR@v1",
  modelUrl: "https://huggingface.co/tysirai/CRNN-STR-ONNX/resolve/6669b835538cfc80b907fa9c78067cf5e38ace35/model.onnx",
  modelSha256: "8646604175f6c8d3c2d629d7e72d157de7a5e35bffea6f6adb4ee91d288d0faa",
  height: 32,
  width: 100,
  characters: "0123456789abcdefghijklmnopqrstuvwxyz",
};
