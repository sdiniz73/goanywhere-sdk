from dataclasses import dataclass, field

from goa_core.models.module import Module
from goa_core.models.task import Task


@dataclass
class VariableReference:

    name: str

    declarations: list[Task] = field(default_factory=list)

    writes: list[Task] = field(default_factory=list)

    reads: list[Task] = field(default_factory=list)

    modules: set[Module] = field(default_factory=set)

    @property
    def total_references(self):

        return (
            len(self.declarations)
            + len(self.writes)
            + len(self.reads)
        )