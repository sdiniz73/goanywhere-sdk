import re

from goa_core.analyzers.base_analyzer import Analyzer
from goa_core.models.variable_reference import VariableReference


VARIABLE_PATTERN = re.compile(r"\$\{([^}]+)\}")


class VariableAnalyzer(Analyzer):

    def analyze(self, project):

        variables = {}

        #
        # Primeiro registra todas as variáveis declaradas
        #

        for variable in project.index.variables:

            ref = variables.setdefault(
                variable.name,
                VariableReference(variable.name)
            )

            ref.declarations.append(variable)

        #
        # Depois percorre apenas Tasks
        #

        for task in project.index.tasks:

            module = project.index.task_to_module.get(task)

            for value in task.attributes.values():

                if not isinstance(value, str):
                    continue

                matches = VARIABLE_PATTERN.findall(value)

                for name in matches:

                    ref = variables.setdefault(
                        name,
                        VariableReference(name)
                    )

                    ref.reads.append(task)

                    if module:
                        ref.modules.add(module)

        return variables