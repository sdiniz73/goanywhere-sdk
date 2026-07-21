project = parser.parse("PROJETO.xml")

pipeline = AnalysisPipeline()

pipeline.register(SqlAnalyzer())

result = pipeline.run(project)

print(result.sql.statistics())

for table in result.sql.all_tables():

    print(table)