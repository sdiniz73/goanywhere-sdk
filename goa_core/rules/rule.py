from abc import ABC
from abc import abstractmethod


class Rule(ABC):

    id = ""

    title = ""

    severity = "INFO"

    @abstractmethod
    def evaluate(self, project):

        pass