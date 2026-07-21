from __future__ import annotations

from collections import defaultdict

from goa_core.models.sql_statement import SqlStatement
from goa_core.models.sql_statistics import SqlStatistics


class SqlRepository:

    def __init__(self):
        self._statements: list[SqlStatement] = []

        self._tables = defaultdict(list)
        self._connections = defaultdict(list)
        self._operations = defaultdict(list)

    # ---------------------------------------------------------

    def add(self, statement: SqlStatement) -> None:

        self._statements.append(statement)

        if statement.connection:
            self._connections[statement.connection].append(statement)

        self._operations[statement.operation.upper()].append(statement)

        for table in statement.tables:
            self._tables[table.upper()].append(statement)

    # ---------------------------------------------------------

    def all(self) -> list[SqlStatement]:
        return list(self._statements)

    # ---------------------------------------------------------

    def all_tables(self) -> list[str]:
        return sorted(self._tables.keys())

    # ---------------------------------------------------------

    def all_connections(self) -> list[str]:
        return sorted(self._connections.keys())

    # ---------------------------------------------------------

    def selects(self):
        return self.by_operation("SELECT")

    def inserts(self):
        return self.by_operation("INSERT")

    def updates(self):
        return self.by_operation("UPDATE")

    def deletes(self):
        return self.by_operation("DELETE")

    def merges(self):
        return self.by_operation("MERGE")

    # ---------------------------------------------------------

    def find_table(self, table: str) -> list[SqlStatement]:
        return self._tables.get(table.upper(), [])

    # ---------------------------------------------------------

    def find_connection(self, connection: str) -> list[SqlStatement]:
        return self._connections.get(connection, [])

    # ---------------------------------------------------------

    def statistics(self) -> SqlStatistics:

        return SqlStatistics(
            total_queries=len(self._statements),
            selects=len(self.selects()),
            inserts=len(self.inserts()),
            updates=len(self.updates()),
            deletes=len(self.deletes()),
            merges=len(self.merges()),
            tables=len(self._tables),
            connections=len(self._connections),
        )
        
    def __len__(self):
    return len(self._statements)

    def __iter__(self):
        return iter(self._statements)

    def total(self) -> int:
        return len(self._statements)

    def is_empty(self) -> bool:
        return len(self._statements) == 0

    def by_operation(self, operation: str):
        return self._operations.get(operation.upper(), [])