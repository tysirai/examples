# A TysirAI plugin

A template package, `tysirai-shapes`, that adds to TysirAI what a new topic needs: a node, a task with its roles, a label reader, a metric, a dataset card and a protocol. [`plugin.ipynb`](plugin.ipynb) installs it, draws a small dataset of shapes, trains a model of the node with a loss of its own in a plain PyTorch loop, and evaluates it on the protocol with the metric of the plugin.

| File | What it is |
|---|---|
| `pyproject.toml` | the package and its two entry points, `tysirai.nodes` and `tysirai.metrics` |
| `src/tysirai_shapes/__init__.py` | imported by TysirAI: registers the node, the taxonomy and the label reader |
| `src/tysirai_shapes/nodes.py` | the node `shapes.SmallCNN@1`, its ports and its role |
| `src/tysirai_shapes/taxonomy.yaml` | the task `toy/shapes` and the role `backbone: cnn` |
| `src/tysirai_shapes/metrics/` | the card of `top2_accuracy` and its scorer |
| `make_data.py` | draws the images and writes the dataset card with their SHA-256 |
| `catalog/protocols/shapes/benchmark-v1.yaml` | the protocol `shapes/benchmark@v1` |

To start your own plugin, copy this folder, rename the package and the prefix `shapes.` of the node types, and replace the shapes with your task. The images are drawn at run time; none is stored here.

CI runs the notebook on the pinned release, on the latest release and on the main branch of TysirAI, so a change of TysirAI that breaks a plugin is found before a release.
