from dataclasses import dataclass


@dataclass(frozen=True)
class GraphEdge:

    source: str

    relation: str

    target: str