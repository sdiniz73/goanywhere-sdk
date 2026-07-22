from abc import ABC, abstractmethod


class Analyzer(ABC):
    """
    Classe base para todos os analyzers.

    Cada analyzer:

    - recebe um Project;
    - retorna um resultado específico;
    - informa em qual atributo do AnalysisResult o
      resultado será armazenado.
    """

    result_key: str

    @abstractmethod
    def analyze(self, project):
        """
        Executa a análise e retorna o resultado.

        Parameters
        ----------
        project
            Projeto já parseado.

        Returns
        -------
        object
            Resultado específico do analyzer.
        """
        raise NotImplementedError