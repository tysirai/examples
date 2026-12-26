"""TysirAI shapes: a template plugin.

TysirAI imports this module through the entry point `tysirai.nodes` (see `pyproject.toml`):
importing it registers the node `shapes.SmallCNN@1`, the taxonomy of the task `toy/shapes`
and the label reader `shapes.folders`.
"""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path
from typing import Any

from tysirai.core.taxonomy import register_taxonomy
from tysirai.data.loaders import register_labels

from tysirai_shapes.nodes import SmallCNN

__all__ = ["CLASSES", "SmallCNN"]

CLASSES = ["circle", "square", "triangle"]

register_taxonomy(files("tysirai_shapes") / "taxonomy.yaml")


def read_folders(root: Path, images: list[str]) -> dict[str, dict[str, Any]]:
    """The label of each image of a copy laid out as `<split>/<class>/<n>.png`."""
    return {rel: {"shape": CLASSES.index(Path(rel).parent.name)} for rel in images}


register_labels("shapes.folders", read_folders)
