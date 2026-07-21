from goa_core.parser.project_reader import ProjectReader


def main():

    reader = ProjectReader()

    project = reader.read("PROJETO.xml")

    print()
    print("=" * 60)
    print("PROJECT")
    print("=" * 60)

    print(f"Name        : {project.name}")
    print(f"Version     : {project.version}")
    print(f"Main Module : {project.main_module}")
    print(f"Description : {project.description}")

    print()
    print(f"Modules : {len(project.children)}")


if __name__ == "__main__":
    main()