from __future__ import annotations

import xml.etree.ElementTree as ET

from goa_core.models.task import Task

from .base_parser import BaseParser


class DefaultTaskParser(BaseParser):
    """
    Parser genérico para qualquer task do GoAnywhere.

    Quando não existir um parser especializado, este parser
    preserva toda a estrutura XML na AST.
    """

    @property
    def tag(self) -> str:
        return "*"

    def parse(self, element: ET.Element) -> Task:
        task = Task()

        task.name = (
            element.attrib.get("label")
            or element.attrib.get("name")
            or element.tag
        )

        task.attributes = dict(element.attrib)

        # Preserva a tag XML original.
        task.attributes["tag"] = element.tag

        text = (element.text or "").strip()

        if text:
            task.attributes["text"] = text

        for child in element:
            task.add_child(self.parse(child))

        return task