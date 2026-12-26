"""The node of the template: a small CNN that gives one probability per shape."""

from __future__ import annotations

from typing import Any, ClassVar

import torch
from torch import nn

from tysirai.core.node import Node
from tysirai.core.registry import register_node
from tysirai.core.types import Port, Tensor


@register_node("shapes.SmallCNN@1", roles={"backbone": "cnn"})
class SmallCNN(Node):
    """uint8 images `(B, 3, H, W)` to the probabilities of `classes` shapes `(B, K)`; `features`
    is the pooled output of the convolutions, `(B, 32)`."""

    inputs: ClassVar[dict[str, Port]] = {"images": Tensor("B", 3, "H", "W", dtype="uint8")}
    outputs: ClassVar[dict[str, Port]] = {
        "features": Tensor("B", 32, semantic="features"),
        "logits": Tensor("B", "K", semantic="cls.logits"),
        "probs": Tensor("B", "K", semantic="cls.probs"),
    }

    def __init__(self, classes: int = 3) -> None:
        super().__init__()
        self.convs = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(1), nn.Flatten(),
        )  # fmt: skip
        self.head = nn.Linear(32, classes)

    def forward(self, **inputs: Any) -> dict[str, Any]:
        x = inputs["images"].float() / 255.0
        features = self.convs(x)
        logits = self.head(features)
        return {"features": features, "logits": logits, "probs": torch.softmax(logits, dim=1)}
