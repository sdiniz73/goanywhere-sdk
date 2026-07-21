import re

from goa_core.models.sql_statement import SqlStatement


class SqlParser:

    TABLE_REGEX = re.compile(
        r"\b(FROM|JOIN|UPDATE|INTO|MERGE\s+INTO)\s+([A-Z0-9_\.]+)",
        re.IGNORECASE,
    )

    VARIABLE_REGEX = re.compile(
        r"\$\{([^}]+)\}"
    )

    def parse(self, sql: str) -> SqlStatement:

        statement = SqlStatement(
            operation="UNKNOWN",
            raw_sql=sql,
        )

        upper = sql.upper().strip()

        for keyword in (
            "SELECT",
            "INSERT",
            "UPDATE",
            "DELETE",
            "MERGE",
        ):

            if upper.startswith(keyword):
                statement.operation = keyword
                break

        statement.tables = [
            match[1]
            for match in self.TABLE_REGEX.findall(sql)
        ]

        statement.variables = self.VARIABLE_REGEX.findall(sql)

        return statement