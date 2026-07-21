from __future__ import annotations

import xml.etree.ElementTree as ET

from goa_core.models.project import Project

from .base_parser import BaseParser
from .default_task_parser import DefaultTaskParser
from .module_parser import ModuleParser
from .parser_registry import ParserRegistry


class ProjectParser(BaseParser):
    """
    Parser responsável por converter a tag <project> em um Project.
    """

    def __init__(self) -> None:
        self.registry = ParserRegistry()

        self.registry.register(ModuleParser())
        self.registry.set_default(DefaultTaskParser())

    @property
    def tag(self) -> str:
        return "project"

    def parse(self, root: ET.Element) -> Project:
        project = Project()

        project.name = root.attrib.get("name", "")
        project.version = root.attrib.get("version")
        project.main_module = root.attrib.get("mainModule")
        project.log_level = root.attrib.get("logLevel")

        project.thread_safe = (
            root.attrib.get("threadSafe", "false").lower() == "true"
        )

        project.attributes = dict(root.attrib)

        for child in root:

            if child.tag == "description":
                project.description = (child.text or "").strip()
                continue

            parser = self.registry.get(child.tag)

            node = parser.parse(child)

            project.add_child(node)

        return project