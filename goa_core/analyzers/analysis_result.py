from dataclasses import dataclass, field

from goa_core.models.dependency_graph import DependencyGraph
from goa_core.models.project import Project
from goa_core.models.project_statistics import ProjectStatistics
from goa_core.models.sql_repository import SqlRepository

@dataclass
class AnalysisResult:
    """
    Centraliza todos os resultados produzidos pelos analyzers.
    """

    project: Project

    statistics: ProjectStatistics | None = None

    dependency_graph: DependencyGraph | None = None

    variables: dict = field(default_factory=dict)

    sql: SqlRepository = field(default_factory=SqlRepository)

    rest: dict = field(default_factory=dict)

    cloud: dict = field(default_factory=dict)

    rules: list = field(default_factory=list)

    metrics: dict = field(default_factory=dict)