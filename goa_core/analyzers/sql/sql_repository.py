from collections import defaultdict

from goa_core.models.sql_statement import SqlStatement


class SqlRepository:

    def __init__(self):

        self.statements = []

        self.tables = defaultdict(list)

        self.operations = defaultdict(list)

        self.variables = defaultdict(list)

    # -----------------------------------------------------

    def add(self, statement: SqlStatement):

        self.statements.append(statement)

        self.operations[statement.operation].append(statement)

        for table in statement.tables:
            self.tables[table].append(statement)

        for variable in statement.variables:
            self.variables[variable].append(statement)

    # -----------------------------------------------------

    def all_tables(self):

        return sorted(self.tables.keys())

    def all_operations(self):

        return sorted(self.operations.keys())

    def find_table(self, table):

        return self.tables.get(table, [])

    def find_variable(self, variable):

        return self.variables.get(variable, [])