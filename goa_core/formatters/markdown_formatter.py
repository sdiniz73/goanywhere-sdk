from goa_core.formatters.base_formatter import Formatter


class MarkdownFormatter(Formatter):

    def format(self, stats):

        md = []

        md.append(f"# {stats.project_name}")
        md.append("")

        md.append("## Informações Gerais")
        md.append("")

        md.append("|Campo|Valor|")
        md.append("|---|---|")
        md.append(f"|Versão|{stats.version}|")
        md.append(f"|Módulos|{stats.module_count}|")
        md.append(f"|Variáveis|{stats.variable_count}|")
        md.append(f"|Tasks|{stats.task_count}|")
        md.append(f"|Profundidade Máxima|{stats.max_depth}|")

        md.append("")
        md.append("## Tasks por Tipo")
        md.append("")

        md.append("|Tipo|Quantidade|")
        md.append("|---|---:|")

        for task, total in sorted(stats.task_types.items()):
            md.append(f"|{task}|{total}|")

        md.append("")
        md.append("## Tasks por Módulo")
        md.append("")

        md.append("|Módulo|Tasks|")
        md.append("|---|---:|")

        for module, total in sorted(
                stats.modules.items(),
                key=lambda x: x[1],
                reverse=True):

            md.append(f"|{module}|{total}|")

        return "\n".join(md)