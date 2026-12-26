"""Draw the Shapes dataset of the template and write its card into the local catalog.

    python make_data.py DATA CATALOG

DATA gets `train/<class>/<n>.png` and `test/<class>/<n>.png` (32 x 32 RGB: a circle, a square or a
triangle of a random size, place and color on a noisy background, seed 0); CATALOG gets
`Shapes/card.yaml`, with the SHA-256 of every image. The images are drawn again on each
run, so the card is written with them.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from tysirai.catalog.cards import DatasetCard
from tysirai.hosts.integrity import sha256_file
from tysirai_shapes import CLASSES

SIZES = {"train": 300, "test": 150}


def draw(shape: str, rng: np.random.Generator) -> Image.Image:
    noise = rng.integers(0, 60, (32, 32, 3), dtype=np.uint8)
    image = Image.fromarray(noise)
    pen = ImageDraw.Draw(image)
    r = int(rng.integers(6, 12))
    x, y = (int(v) for v in rng.integers(r, 32 - r, 2))
    color = tuple(int(v) for v in rng.integers(120, 256, 3))
    if shape == "circle":
        pen.ellipse([x - r, y - r, x + r, y + r], fill=color)
    elif shape == "square":
        pen.rectangle([x - r, y - r, x + r, y + r], fill=color)
    else:
        pen.polygon([(x, y - r), (x - r, y + r), (x + r, y + r)], fill=color)
    return image


def main(data: Path, catalog: Path) -> None:
    rng = np.random.default_rng(0)
    splits: dict[str, list[str]] = {}
    for split, n in SIZES.items():
        splits[split] = []
        for i in range(n):
            shape = CLASSES[i % len(CLASSES)]
            rel = f"{split}/{shape}/{i:04d}.png"
            (data / rel).parent.mkdir(parents=True, exist_ok=True)
            draw(shape, rng).save(data / rel)
            splits[split].append(rel)
    card = DatasetCard.parse(
        {
            "name": "you/Shapes",
            "version": "v1",
            "title": "Shapes (template)",
            "tasks": ["toy/shapes"],
            "license": {
                "name": "CC0-1.0",
                "redistribution": "allowed",
                "commercial": "allowed",
                "checked": "2026-12-26",
            },
            "acquire": {"access": "open", "source": "https://github.com/tysirai/examples"},
            "governance": {"access": "public", "allowed_uses": ["research"]},
            "samples": {"id": "{path}", "media": {"image": "image"}},
            "layers": {"shape": {"type": "cls.label", "scheme": " / ".join(CLASSES)}},
            "splits": {s: {"size": len(files)} for s, files in splits.items()},
            "variants": {
                "folder": {
                    "format": "image-folder",
                    "labels": "shapes.folders",
                    "columns": {"image": "path", "shape": "shape"},
                    "splits": splits,
                    "files": {rel: sha256_file(data / rel) for files in splits.values() for rel in files},
                }
            },
        }
    )
    print("wrote", card.save(catalog / "Shapes"))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
