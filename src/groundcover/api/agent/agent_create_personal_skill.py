from __future__ import annotations

from http import HTTPStatus
from typing import Any

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.agent_create_personal_skill_response_200 import AgentCreatePersonalSkillResponse200
from ...models.agent_create_personal_skill_response_400 import AgentCreatePersonalSkillResponse400
from ...models.agent_create_personal_skill_response_401 import AgentCreatePersonalSkillResponse401
from ...models.agent_create_personal_skill_response_403 import AgentCreatePersonalSkillResponse403
from ...models.agent_create_personal_skill_response_409 import AgentCreatePersonalSkillResponse409
from ...models.agent_create_personal_skill_response_413 import AgentCreatePersonalSkillResponse413
from ...models.agent_create_personal_skill_response_422 import AgentCreatePersonalSkillResponse422
from ...models.agent_create_personal_skill_response_500 import AgentCreatePersonalSkillResponse500
from ...models.agent_create_personal_skill_response_502 import AgentCreatePersonalSkillResponse502
from ...models.agent_create_personal_skill_response_503 import AgentCreatePersonalSkillResponse503
from ...models.agent_scoped_skill_create_request_contains_the_payload_for_creating_a_personal_or_organizational_skill import (
    AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
)
from ..._generated_types import Response


def _get_kwargs(
    *,
    body: AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/agent/skills/personal",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AgentCreatePersonalSkillResponse200.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = AgentCreatePersonalSkillResponse400.from_dict(response.json()) if response.content else None

        return response_400

    if response.status_code == 401:
        response_401 = AgentCreatePersonalSkillResponse401.from_dict(response.json()) if response.content else None

        return response_401

    if response.status_code == 403:
        response_403 = AgentCreatePersonalSkillResponse403.from_dict(response.json()) if response.content else None

        return response_403

    if response.status_code == 409:
        response_409 = AgentCreatePersonalSkillResponse409.from_dict(response.json()) if response.content else None

        return response_409

    if response.status_code == 413:
        response_413 = AgentCreatePersonalSkillResponse413.from_dict(response.json()) if response.content else None

        return response_413

    if response.status_code == 422:
        response_422 = AgentCreatePersonalSkillResponse422.from_dict(response.json()) if response.content else None

        return response_422

    if response.status_code == 500:
        response_500 = AgentCreatePersonalSkillResponse500.from_dict(response.json()) if response.content else None

        return response_500

    if response.status_code == 502:
        response_502 = AgentCreatePersonalSkillResponse502.from_dict(response.json()) if response.content else None

        return response_502

    if response.status_code == 503:
        response_503 = AgentCreatePersonalSkillResponse503.from_dict(response.json()) if response.content else None

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
) -> Response[
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
]:
    """Create a personal skill

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCreatePersonalSkillResponse200 | AgentCreatePersonalSkillResponse400 | AgentCreatePersonalSkillResponse401 | AgentCreatePersonalSkillResponse403 | AgentCreatePersonalSkillResponse409 | AgentCreatePersonalSkillResponse413 | AgentCreatePersonalSkillResponse422 | AgentCreatePersonalSkillResponse500 | AgentCreatePersonalSkillResponse502 | AgentCreatePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
) -> (
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
    | None
):
    """Create a personal skill

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCreatePersonalSkillResponse200 | AgentCreatePersonalSkillResponse400 | AgentCreatePersonalSkillResponse401 | AgentCreatePersonalSkillResponse403 | AgentCreatePersonalSkillResponse409 | AgentCreatePersonalSkillResponse413 | AgentCreatePersonalSkillResponse422 | AgentCreatePersonalSkillResponse500 | AgentCreatePersonalSkillResponse502 | AgentCreatePersonalSkillResponse503
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
) -> Response[
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
]:
    """Create a personal skill

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCreatePersonalSkillResponse200 | AgentCreatePersonalSkillResponse400 | AgentCreatePersonalSkillResponse401 | AgentCreatePersonalSkillResponse403 | AgentCreatePersonalSkillResponse409 | AgentCreatePersonalSkillResponse413 | AgentCreatePersonalSkillResponse422 | AgentCreatePersonalSkillResponse500 | AgentCreatePersonalSkillResponse502 | AgentCreatePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalSkill,
) -> (
    AgentCreatePersonalSkillResponse200
    | AgentCreatePersonalSkillResponse400
    | AgentCreatePersonalSkillResponse401
    | AgentCreatePersonalSkillResponse403
    | AgentCreatePersonalSkillResponse409
    | AgentCreatePersonalSkillResponse413
    | AgentCreatePersonalSkillResponse422
    | AgentCreatePersonalSkillResponse500
    | AgentCreatePersonalSkillResponse502
    | AgentCreatePersonalSkillResponse503
    | None
):
    """Create a personal skill

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCreatePersonalSkillResponse200 | AgentCreatePersonalSkillResponse400 | AgentCreatePersonalSkillResponse401 | AgentCreatePersonalSkillResponse403 | AgentCreatePersonalSkillResponse409 | AgentCreatePersonalSkillResponse413 | AgentCreatePersonalSkillResponse422 | AgentCreatePersonalSkillResponse500 | AgentCreatePersonalSkillResponse502 | AgentCreatePersonalSkillResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
