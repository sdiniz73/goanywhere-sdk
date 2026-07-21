from pathlib import Path

from goa_core.parser.project_parser import ProjectParser

parser = ProjectParser()

project = parser.parse(
    Path("PROJETO.xml")
)

print(project.name)

print(len(project.modules))