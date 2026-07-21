from goa_core.analyzers.base_analyzer import Analyzer
from goa_core.analyzers.sql.sql_parser import SqlParser


class SqlAnalyzer(Analyzer):

    name = "SQL"

    def __init__(self):

        self.parser = SqlParser()

    def analyze(self, result):

        sqls = []

        tasks = result.project.index.tasks_by_type.get(
            "database",
            []
        )

        for task in tasks:

            sql = task.attributes.get("sql")

            if not sql:
                continue

            sqls.append(
                self.parser.parse(sql)
            )

        result.sql = sqls