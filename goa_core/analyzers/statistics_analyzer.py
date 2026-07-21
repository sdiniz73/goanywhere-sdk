from collections import defaultdict

from goa_core.analyzers.base_analyzer import Analyzer
from goa_core.models.module import Module
from goa_core.models.project_statistics import ProjectStatistics
from goa_core.models.task import Task
from goa_core.models.variable import Variable


class StatisticsAnalyzer(Analyzer):

    def analyze(self, project):

        stats = ProjectStatistics()

        stats.project_name = project.name
        stats.version = project.version

        module_tasks = defaultdict(int)

        for node in project.walk():

            stats.max_depth = max(
                stats.max_depth,
                node.depth
            )

            if isinstance(node, Module):

                stats.module_count += 1

            elif isinstance(node, Variable):

                stats.variable_count += 1

            elif isinstance(node, Task):

                stats.increment_task(node.task_type)

                module = self._find_module(node)

                if module:
                    module_tasks[module.name] += 1

        stats.modules = dict(module_tasks)

        return stats

    # -----------------------------------------

    def _find_module(self, node):

        parent = node.parent

        while parent:

            if isinstance(parent, Module):
                return parent

            parent = parent.parent

        return None