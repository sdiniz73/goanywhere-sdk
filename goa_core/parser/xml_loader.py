from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET


class XmlLoader:
    """
    Responsável por carregar um arquivo XML.

    Esta classe apenas lê o arquivo e devolve o elemento raiz.
    Nenhuma interpretação do conteúdo é realizada aqui.
    """

    def load(self, filename: str | Path) -> ET.Element:
        """
        Carrega um arquivo XML e retorna seu elemento raiz.

        Args:
            filename: Caminho do arquivo XML.

        Returns:
            ET.Element: Elemento raiz do XML.
        """

        path = Path(filename)

        tree = ET.parse(path)

        return tree.getroot()