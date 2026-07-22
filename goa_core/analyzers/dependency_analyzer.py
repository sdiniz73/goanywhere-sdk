from goa_core.analyzers.base_analyzer import Analyzer
from goa_core.models.dependency_graph import DependencyGraph
from goa_core.models.module import Module
from goa_core.models.task import Task


class DependencyAnalyzer(Analyzer):

    def analyze(self, project):

        graph = DependencyGraph()

        current_module = None

        for node in project.walk():

            if isinstance(node, Module):
                current_module = node
                continue

            if not isinstance(node, Task):
                continue

            if node.task_type != "callModule":
                continue

            target = (
                node.attributes.get("module")
                or node.attributes.get("moduleName")
                or node.attributes.get("name")
            )

            if not target:
                continue

            if current_module is None:
                continue

            graph.add_dependency(
                current_module.name,
                target
            )

        return graph