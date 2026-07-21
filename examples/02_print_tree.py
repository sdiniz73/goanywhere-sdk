from goa_core.parser.project_reader import ProjectReader


def print_node(node, indent=0):

    print(" " * indent + f"- {node.__class__.__name__}: {node.name}")

    for child in node.children:

        print_node(child, indent + 4)


reader = ProjectReader()

project = reader.read("PROJETO.xml")

print_node(project)