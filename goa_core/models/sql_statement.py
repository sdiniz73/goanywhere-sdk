@dataclass
class SqlStatement:

    raw_sql: str

    operation: str

    connection: str | None

    module_name: str |None

    project_name: str |None

    task_id: str |None

    task_name: str |None

    tables: list[str]

    columns: list[str]

    variables: list[str]

    joins: list[str]