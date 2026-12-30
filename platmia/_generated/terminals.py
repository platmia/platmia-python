# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Iterator, Optional

from .._resource import Resource
from . import types


class Terminals(Resource):
    """Los equipos donde tus clientes pagan."""

    def list(
        self,
        params: Optional[types.TerminalListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.TerminalList:
        """Listar terminales

        Los terminales de tu cuenta, del más nuevo al más antiguo.
        """
        answer: types.TerminalList = self._request(
            "GET",
            "/v1/terminals",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def iterate(
        self,
        params: Optional[types.TerminalListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Iterator[types.Terminal]:
        """Listar terminales, uno por uno y del más nuevo al más antiguo: pide la página siguiente cuando la anterior se termina.

        Indica desde dónde con `starting_after`; `ending_before` es para `list`.
        """
        return self._paginate("/v1/terminals", params, timeout=timeout, max_retries=max_retries)

    def create(
        self,
        body: types.TerminalCreate,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Terminal:
        """Crear un terminal

        Registra un terminal en tu cuenta. Cada proveedor pide datos distintos: sigue la [guía de tu proveedor](https://platmia.com/docs/proveedores). Antes, habilita la integración con ese proveedor en Integraciones, en el panel de Platmia.

        Códigos de error: `invalid_terminal_type`, `invalid_app`, `terminal_pairing_required`.
        """
        answer: types.Terminal = self._request(
            "POST",
            "/v1/terminals",
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def get(
        self,
        id: str,
        params: Optional[types.TerminalGetParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Terminal:
        """Obtener un terminal

        Devuelve un terminal de tu cuenta.
        """
        answer: types.Terminal = self._request(
            "GET",
            self._path("/v1/terminals/{id}", id),
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def update(
        self,
        id: str,
        body: types.TerminalUpdate,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Terminal:
        """Actualizar un terminal

        Cambia los datos de un terminal. Sólo cambian los campos que envías; el proveedor (`type`) no se puede cambiar.

        Códigos de error: `invalid_terminal_type`, `invalid_app`, `terminal_pairing_required`.
        """
        answer: types.Terminal = self._request(
            "PUT",
            self._path("/v1/terminals/{id}", id),
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def delete(
        self,
        id: str,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Terminal:
        """Eliminar un terminal

        El terminal deja de aparecer en tu cuenta y ya no puedes enviarle pagos. Los pagos que recibió se conservan.
        """
        answer: types.Terminal = self._request(
            "DELETE",
            self._path("/v1/terminals/{id}", id),
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def pair(
        self,
        id: str,
        body: types.TerminalPairing,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Terminal:
        """Vincular un terminal Bci Pagos

        Asocia el equipo físico a este terminal con el código que muestra su pantalla. En el equipo, abre la aplicación Agente TCloud: Config > Connection Mode > Cloud > Bind New EPOS. Al vincular, el número de serie del equipo queda en `external_id` y el terminal puede recibir cobros. Sólo para terminales Bci Pagos.

        Códigos de error: `invalid_terminal_type`, `invalid_app`, `invalid_app_credentials`, `unable_to_pair_terminal`.
        """
        answer: types.Terminal = self._request(
            "POST",
            self._path("/v1/terminals/{id}/pairing", id),
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer
