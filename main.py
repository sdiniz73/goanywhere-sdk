from pathlib import Path

from goa_core.analyzers.statistics_analyzer import StatisticsAnalyzer
from goa_core.formatters.console_formatter import ConsoleFormatter
from goa_core.formatters.markdown_formatter import MarkdownFormatter

# ...

stats = StatisticsAnalyzer().analyze(project)

console = ConsoleFormatter()

print(console.format(stats))

markdown = MarkdownFormatter()

output = Path("output")
output.mkdir(exist_ok=True)

(output / "Projeto.md").write_text(
    markdown.format(stats),
    encoding="utf-8"
)

print()
print("✔ Markdown gerado em output/Projeto.md")