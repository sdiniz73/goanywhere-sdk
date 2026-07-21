from __future__ import annotations

from dataclasses import dataclass

from .node import Node


@dataclass
class Module(Node):
    """
    Representa um módulo do GoAnywhere.

    Um projeto pode possuir um ou mais módulos. Cada módulo
    contém tarefas (Task) organizadas em uma árvore.
    """

    on_error: str | None = None