from dataclasses import dataclass, field


@dataclass
class DatabaseInfo:

    connection: str | None = None

    sql: str | None = None

    timeout: int | None = None

    fetch_size: int | None = None

    operation: str | None = None

    tables: list[str] = field(default_factory=list)

    variables: list[str] = field(default_factory=list)