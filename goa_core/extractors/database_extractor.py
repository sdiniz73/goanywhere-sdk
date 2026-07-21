import re

from goa_core.extractors.base_extractor import BaseExtractor
from goa_core.models.database_info import DatabaseInfo


class DatabaseExtractor(BaseExtractor):

    def supports(self, task):

        return task.task_type == "database"

    def extract(self, task):

        info = DatabaseInfo()

        info.connection = task.attributes.get("connection")

        info.sql = task.attributes.get("sql")

        info.timeout = task.attributes.get("timeout")

        info.fetch_size = task.attributes.get("fetchSize")

        #
        # Primeira versão.
        # Na Sprint seguinte entraremos com parser SQL.
        #

        sql = info.sql or ""

        upper = sql.upper()

        for keyword in (
            "SELECT",
            "INSERT",
            "UPDATE",
            "DELETE",
            "MERGE"
        ):

            if upper.startswith(keyword):

                info.operation = keyword

                break

        info.variables = re.findall(
            r"\$\{([^}]+)\}",
            sql
        )

        return info