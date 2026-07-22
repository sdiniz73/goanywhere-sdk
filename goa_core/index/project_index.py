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

        # Novo índice
        self.task_to_module = {}

    # -------------------------------------------------

    def build(self, project):

        current_module = None

        for node in project.walk():

            if isinstance(node, Module):

                current_module = node

                self.modules.append(node)

                self.modules_by_name[node.name] = node

            elif isinstance(node, Variable):

                self.variables.append(node)

                self.variables_by_name[node.name].append(node)

            elif isinstance(node, Task):

                self.tasks.append(node)

                self.tasks_by_type[node.task_type].append(node)

                if current_module is not None:
                    self.task_to_module[node] = current_module

        return self