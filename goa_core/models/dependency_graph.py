from dataclasses import dataclass, field


@dataclass
class DependencyGraph:
    """
    Grafo simples de dependências entre módulos.
    """

    edges: dict[str, set[str]] = field(default_factory=dict)

    def add_dependency(self, source: str, target: str):

        self.edges.setdefault(source, set()).add(target)

    def dependencies_of(self, module: str):

        return sorted(self.edges.get(module, []))

    def modules(self):

        return sorted(self.edges.keys())

    def callers_of(self, module: str):

        callers = []

        for source, targets in self.edges.items():

            if module in targets:
                callers.append(source)

        return sorted(callers)