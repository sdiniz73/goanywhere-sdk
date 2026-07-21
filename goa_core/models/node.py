from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterator, Optional, TypeVar


T = TypeVar("T", bound="Node")


@dataclass
class Node:
    """
    Classe base da AST.

    Toda estrutura da árvore deriva desta classe.

    Responsabilidades:
        - Relacionamento pai/filhos
        - Navegação da árvore
        - Busca de nós
        - Informações estruturais

    Esta classe NÃO possui qualquer conhecimento sobre GoAnywhere.
    """

    name: str = ""

    parent: Optional["Node"] = None

    children: list["Node"] = field(default_factory=list)

    attributes: dict[str, Any] = field(default_factory=dict)

    line: int | None = None

    # ------------------------------------------------------------------

    def add_child(self, child: "Node") -> None:
        """
        Adiciona um filho ao nó atual.
        """

        child.parent = self
        self.children.append(child)

    # ------------------------------------------------------------------

    def remove_child(self, child: "Node") -> None:
        """
        Remove um filho da árvore.
        """

        self.children.remove(child)
        child.parent = None

    # ------------------------------------------------------------------

    @property
    def root(self) -> "Node":
        """
        Retorna o nó raiz da árvore.
        """

        node = self

        while node.parent:
            node = node.parent

        return node

    # ------------------------------------------------------------------

    @property
    def depth(self) -> int:
        """
        Retorna a profundidade do nó.
        """

        depth = 0
        node = self.parent

        while node:
            depth += 1
            node = node.parent

        return depth

    # ------------------------------------------------------------------

    @property
    def path(self) -> str:
        """
        Retorna o caminho completo do nó.
        """

        parts: list[str] = []

        node: Optional["Node"] = self

        while node:
            if node.name:
                parts.append(node.name)

            node = node.parent

        return "/".join(reversed(parts))

    # ------------------------------------------------------------------

    def walk(self) -> Iterator["Node"]:
        """
        Percorre a árvore em profundidade (Depth-First Search).
        """

        yield self

        for child in self.children:
            yield from child.walk()

    # ------------------------------------------------------------------

    def find(self, cls: type[T]) -> Iterator[T]:
        """
        Localiza todos os nós do tipo informado.
        """

        for node in self.walk():
            if isinstance(node, cls):
                yield node

    # ------------------------------------------------------------------

    def find_first(self, cls: type[T]) -> T | None:
        """
        Retorna o primeiro nó do tipo informado.
        """

        return next(self.find(cls), None)

    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r})"