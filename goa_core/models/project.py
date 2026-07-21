from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .node import Node


@dataclass
class Project(Node):
    """
    Representa um projeto do GoAnywhere.

    É o nó raiz da AST e concentra as informações gerais
    do projeto, além de servir como ponto de entrada da API.
    """

    version: str = ""

    description: str = ""

    main_module: str = ""

    log_level: str = ""

    thread_safe: bool = False

    metadata: dict[str, Any] = field(default_factory=dict)

    index: Any | None = field(init=False, default=None)

    def build_index(self):
        """
        Constrói o índice do projeto.
        """

        from goa_core.index.project_index import ProjectIndex

        self.index = ProjectIndex().build(self)

        return self.index