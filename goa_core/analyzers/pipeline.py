from goa_core.analyzers.analysis_result import AnalysisResult


class AnalysisPipeline:

    def __init__(self):

        self._analyzers = []

    # -----------------------------------------

    def register(self, analyzer):

        self._analyzers.append(analyzer)

        return self

    # -----------------------------------------

    def run(self, project):

        result = AnalysisResult(project)

        for analyzer in self._analyzers:

            analyzer.analyze(result)

        return result