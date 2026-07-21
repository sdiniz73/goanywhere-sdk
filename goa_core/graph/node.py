from dataclasses import dataclass


@dataclass(frozen=True)
class GraphNode:

    id: str

    type: str

    name: str