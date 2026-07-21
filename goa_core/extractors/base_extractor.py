from abc import ABC
from abc import abstractmethod


class BaseExtractor(ABC):

    @abstractmethod
    def supports(self, task):

        pass

    @abstractmethod
    def extract(self, task):

        pass