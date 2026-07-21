from goa_core.parser.project_reader import ProjectReader


def test_read_project():

    reader = ProjectReader()

    project = reader.read("tests/data/simple_project.xml")

    assert project.name == "ProjetoTeste"

    assert project.description == "Projeto de teste"

    assert len(project.children) == 1

    module = project.children[0]

    assert module.name == "Main"

    assert len(module.children) == 2