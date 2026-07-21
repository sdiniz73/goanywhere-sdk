from __future__ import annotations

from pathlib import Path

from goa_core.models.project import Project
from goa_core.parser.project_parser import ProjectParser
from goa_core.parser.xml_loader import XmlLoader


class ProjectReader:
    """
    Ponto de entrada para leitura de projetos GoAnywhere.

    Coordena o carregamento do XML e sua conversão para a AST.
    """

    def __init__(self) -> None:
        self.loader = XmlLoader()
        self.parser = ProjectParser()

    def read(self, filename: str | Path) -> Project:
        """
        Lê um projeto GoAnywhere a partir de um arquivo XML.

        Args:
            filename: Caminho do arquivo XML.

        Returns:
            Project: Projeto convertido para a AST.
        """

        root = self.loader.load(filename)

        return self.parser.parse(root)