from abc import ABC, abstractmethod

from goa_core.models.project import Project


class Analyzer(ABC):
    """
    Classe base para todos os analisadores.
    """

    @abstractmethod
    def analyze(self, project: Project):
        pass