from goa_core.formatters.base_formatter import Formatter


class ConsoleFormatter(Formatter):

    def format(self, stats):

        lines = []

        lines.append("=" * 70)
        lines.append("GoAnywhere Project Statistics")
        lines.append("=" * 70)

        lines.append(f"Projeto............. {stats.project_name}")
        lines.append(f"Versão.............. {stats.version}")
        lines.append("")

        lines.append(f"Módulos............. {stats.module_count}")
        lines.append(f"Variáveis........... {stats.variable_count}")
        lines.append(f"Tasks............... {stats.task_count}")
        lines.append(f"Profundidade........ {stats.max_depth}")

        lines.append("")
        lines.append("Tasks por tipo")
        lines.append("-" * 70)

        for task, total in sorted(stats.task_types.items()):
            lines.append(f"{task:<30} {total:>8}")

        lines.append("")
        lines.append("Tasks por módulo")
        lines.append("-" * 70)

        for module, total in sorted(
                stats.modules.items(),
                key=lambda x: x[1],
                reverse=True):

            lines.append(f"{module:<30} {total:>8}")

        return "\n".join(lines)