from __future__ import annotations

from dataclasses import dataclass

from .node import Node


@dataclass
class Variable(Node):
    """
    Representa uma variável do GoAnywhere.

    As variáveis são definidas no projeto e podem ser
    referenciadas por tarefas durante a execução.
    """

    value: str = ""

    description: str = ""