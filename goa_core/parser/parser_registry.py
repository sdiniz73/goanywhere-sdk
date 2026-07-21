from __future__ import annotations

from goa_core.parser.base_parser import BaseParser


class ParserRegistry:
    """
    Registro de parsers da SDK.

    Mantém o mapeamento entre uma tag XML e o parser
    responsável por convertê-la em um nó da AST.
    """

    def __init__(self) -> None:
        self._parsers: dict[str, BaseParser] = {}

        self._default_parser: BaseParser | None = None

    def register(self, parser: BaseParser) -> None:
        """
        Registra um parser para uma tag XML.
        """

        self._parsers[parser.tag] = parser

    def set_default(self, parser: BaseParser) -> None:
        """
        Define o parser padrão utilizado quando
        nenhuma tag registrada for encontrada.
        """

        self._default_parser = parser

    def get(self, tag: str) -> BaseParser:
        """
        Retorna o parser associado à tag.

        Caso não exista um parser específico,
        retorna o parser padrão.
        """

        parser = self._parsers.get(tag)

        if parser is not None:
            return parser

        if self._default_parser is None:
            raise ValueError(
                f"Nenhum parser registrado para a tag '{tag}'."
            )

        return self._default_parser