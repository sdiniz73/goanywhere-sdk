from collections import defaultdict

from goa_core.models.module import Module
from goa_core.models.task import Task
from goa_core.models.variable import Variable


class ProjectIndex:
    """
    Índices rápidos do projeto.

    É construído uma única vez após o parsing e utilizado
    por todos os analyzers.
    """

    def __init__(self):

        self.modules = []
        self.variables = []
        self.tasks = []

        self.modules_by_name = {}

        self.tasks_by_type = defaultdict(list)

        self.variables_by_name = defaultdict(list)

    # -------------------------------------------------

    def build(self, project):

        for node in project.walk():

            if isinstance(node, Module):

                self.modules.append(node)

                self.modules_by_name[node.name] = node

            elif isinstance(node, Variable):

                self.variables.append(node)

                self.variables_by_name[node.name].append(node)

            elif isinstance(node, Task):

                self.tasks.append(node)

                self.tasks_by_type[node.task_type].append(node)

        return self