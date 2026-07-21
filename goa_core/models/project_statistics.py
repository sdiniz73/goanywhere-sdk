from dataclasses import dataclass, field


@dataclass
class ProjectStatistics:

    project_name: str = ""
    version: str = ""

    module_count: int = 0
    variable_count: int = 0
    task_count: int = 0

    max_depth: int = 0

    task_types: dict[str, int] = field(default_factory=dict)

    modules: dict[str, int] = field(default_factory=dict)

    def increment_task(self, task_type: str):

        self.task_count += 1

        self.task_types[task_type] = (
            self.task_types.get(task_type, 0) + 1
        )