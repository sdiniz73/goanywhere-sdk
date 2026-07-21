from goa_core.parser.project_reader import ProjectReader


def test_read_project():

    reader = ProjectReader()

    project = reader.read("PROJETO.xml")

    assert project.name == "Shopee 01 - Get Orders API"

    assert project.main_module == "Main"

    assert project.version == "2.0"

    assert len(project.children) > 0