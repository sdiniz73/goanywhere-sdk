from __future__ import annotations

import xml.etree.ElementTree as ET

from goa_core.models.module import Module

from .base_parser import BaseParser
from .default_task_parser import DefaultTaskParser
from .parser_registry import ParserRegistry


class ModuleParser(BaseParser):
    """
    Parser responsável por converter a tag <module> em um Module.
    """

    def __init__(self) -> None:
        self.registry = ParserRegistry()

        # Por enquanto todas as tasks são tratadas
        # pelo parser padrão.
        self.registry.set_default(DefaultTaskParser())

    @property
    def tag(self) -> str:
        return "module"

    def parse(self, element: ET.Element) -> Module:
        module = Module()

        module.name = element.attrib.get("name", "")

        module.attributes = dict(element.attrib)

        for child in element:
            parser = self.registry.get(child.tag)

            module.add_child(
                parser.parse(child)
            )

        return module