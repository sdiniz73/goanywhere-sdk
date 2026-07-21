from __future__ import annotations

from dataclasses import dataclass

from .node import Node


@dataclass
class Task(Node):
    """
    Representa qualquer tarefa do GoAnywhere.

    Esta é a implementação genérica utilizada pela AST.
    Parsers especializados poderão criar subclasses para
    tarefas específicas (SqlTask, RestTask, etc.) quando
    necessário.

    Exemplos de tags:

        - setVariable
        - sql
        - restPost
        - if
        - forLoop
        - print
        - callModule
        - callProject
    """

    # Nome original da tag XML
    tag: str = ""

    # Texto interno (CDATA ou texto simples)
    text: str | None = None

    # Atributos comuns
    version: str | None = None

    label: str | None = None

    disabled: bool = False

    on_error: str | None = None

    execute_only_if: str | None = None

    description: str | None = None

    def __str__(self) -> str:
        return f"{self.tag} ({self.name})"

    @property
    def is_enabled(self) -> bool:
        """
        Indica se a tarefa está habilitada.
        """

        return not self.disabled