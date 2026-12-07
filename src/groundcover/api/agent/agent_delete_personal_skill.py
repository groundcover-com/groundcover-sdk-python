from __future__ import annotations

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.agent_delete_personal_skill_response_200 import AgentDeletePersonalSkillResponse200
from ...models.agent_delete_personal_skill_response_400 import AgentDeletePersonalSkillResponse400
from ...models.agent_delete_personal_skill_response_401 import AgentDeletePersonalSkillResponse401
from ...models.agent_delete_personal_skill_response_403 import AgentDeletePersonalSkillResponse403
from ...models.agent_delete_personal_skill_response_404 import AgentDeletePersonalSkillResponse404
from ...models.agent_delete_personal_skill_response_500 import AgentDeletePersonalSkillResponse500
from ...models.agent_delete_personal_skill_response_502 import AgentDeletePersonalSkillResponse502
from ...models.agent_delete_personal_skill_response_503 import AgentDeletePersonalSkillResponse503
from ..._generated_types import Response


def _get_kwargs(
    skill_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/agent/skills/personal/{skill_id}".format(
            skill_id=quote(str(skill_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AgentDeletePersonalSkillResponse200.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = AgentDeletePersonalSkillResponse400.from_dict(response.json()) if response.content else None

        return response_400

    if response.status_code == 401:
        response_401 = AgentDeletePersonalSkillResponse401.from_dict(response.json()) if response.content else None

        return response_401

    if response.status_code == 403:
        response_403 = AgentDeletePersonalSkillResponse403.from_dict(response.json()) if response.content else None

        return response_403

    if response.status_code == 404:
        response_404 = AgentDeletePersonalSkillResponse404.from_dict(response.json()) if response.content else None

        return response_404

    if response.status_code == 500:
        response_500 = AgentDeletePersonalSkillResponse500.from_dict(response.json()) if response.content else None

        return response_500

    if response.status_code == 502:
        response_502 = AgentDeletePersonalSkillResponse502.from_dict(response.json()) if response.content else None

        return response_502

    if response.status_code == 503:
        response_503 = AgentDeletePersonalSkillResponse503.from_dict(response.json()) if response.content else None

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
]:
    """Delete the caller's personal skill

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDeletePersonalSkillResponse200 | AgentDeletePersonalSkillResponse400 | AgentDeletePersonalSkillResponse401 | AgentDeletePersonalSkillResponse403 | AgentDeletePersonalSkillResponse404 | AgentDeletePersonalSkillResponse500 | AgentDeletePersonalSkillResponse502 | AgentDeletePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        skill_id=skill_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
    | None
):
    """Delete the caller's personal skill

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDeletePersonalSkillResponse200 | AgentDeletePersonalSkillResponse400 | AgentDeletePersonalSkillResponse401 | AgentDeletePersonalSkillResponse403 | AgentDeletePersonalSkillResponse404 | AgentDeletePersonalSkillResponse500 | AgentDeletePersonalSkillResponse502 | AgentDeletePersonalSkillResponse503
    """

    return sync_detailed(
        skill_id=skill_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
]:
    """Delete the caller's personal skill

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDeletePersonalSkillResponse200 | AgentDeletePersonalSkillResponse400 | AgentDeletePersonalSkillResponse401 | AgentDeletePersonalSkillResponse403 | AgentDeletePersonalSkillResponse404 | AgentDeletePersonalSkillResponse500 | AgentDeletePersonalSkillResponse502 | AgentDeletePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        skill_id=skill_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    AgentDeletePersonalSkillResponse200
    | AgentDeletePersonalSkillResponse400
    | AgentDeletePersonalSkillResponse401
    | AgentDeletePersonalSkillResponse403
    | AgentDeletePersonalSkillResponse404
    | AgentDeletePersonalSkillResponse500
    | AgentDeletePersonalSkillResponse502
    | AgentDeletePersonalSkillResponse503
    | None
):
    """Delete the caller's personal skill

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDeletePersonalSkillResponse200 | AgentDeletePersonalSkillResponse400 | AgentDeletePersonalSkillResponse401 | AgentDeletePersonalSkillResponse403 | AgentDeletePersonalSkillResponse404 | AgentDeletePersonalSkillResponse500 | AgentDeletePersonalSkillResponse502 | AgentDeletePersonalSkillResponse503
    """

    return (
        await asyncio_detailed(
            skill_id=skill_id,
            client=client,
        )
    ).parsed
