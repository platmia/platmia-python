"""What every resource of the API shares. The generated classes (`_generated/`) extend it."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any, Iterator, Mapping, Optional
from urllib.parse import quote

from ._errors import PlatmiaError

if TYPE_CHECKING:
    from ._client import Platmia

# An empty id would turn "/v1/payments/{id}" into the address of the list, and "." or ".." are
# steps of a path: the request would go to another address
NOT_AN_ID = ("", ".", "..")


class Resource:
    def __init__(self, client: "Platmia") -> None:
        self._client = client

    def _request(self, method: str, path: str, **options: Any) -> Any:
        return self._client.request(method, path, **options)

    def _path(self, template: str, id: str) -> str:
        if not isinstance(id, str) or id in NOT_AN_ID:
            raise PlatmiaError(f"El id del objeto falta o no es uno: {template}.")
        return template.replace("{id}", quote(id, safe=""))

    def _paginate(self, path: str, params: Optional[Mapping[str, Any]], **options: Any) -> Iterator[Any]:
        """Every object of a list, from the newest: asks for the next page when the one before is used up."""
        query = dict(params or {})
        if query.get("ending_before") is not None:
            raise PlatmiaError(
                "`iterate` recorre la lista del más nuevo al más antiguo: indica desde dónde con `starting_after`. "
                "Para la página anterior a un objeto, usa `list` con `ending_before`."
            )
        while True:
            page = self._request("GET", path, query=query, **options)
            yield from page["data"]
            if not page["has_more"] or not page["next_cursor"]:
                return
            query["starting_after"] = page["next_cursor"]
