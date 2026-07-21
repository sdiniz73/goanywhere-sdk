from __future__ import annotations

from abc import ABC, abstractmethod
import xml.etree.ElementTree as ET

from goa_core.models.node import Node


class BaseParser(ABC):
    """
    Classe base para todos os parsers da SDK.

    Cada parser é responsável por converter uma tag XML
    em um objeto da AST.
    """

    @property
    @abstractmethod
    def tag(self) -> str:
        """
        Nome da tag XML suportada pelo parser.
        """
        raise NotImplementedError

    @abstractmethod
    def parse(self, element: ET.Element) -> Node:
        """
        Converte um elemento XML em um nó da AST.

        Args:
            element: Elemento XML a ser convertido.

        Returns:
            Node: Objeto correspondente na AST.
        """
        raise NotImplementedError