from __future__ import annotations

from http import HTTPStatus
from typing import Any

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.agent_create_org_skill_response_200 import AgentCreateOrgSkillResponse200
from ...models.agent_create_org_skill_response_400 import AgentCreateOrgSkillResponse400
from ...models.agent_create_org_skill_response_401 import AgentCreateOrgSkillResponse401
from ...models.agent_create_org_skill_response_403 import AgentCreateOrgSkillResponse403
from ...models.agent_create_org_skill_response_409 import AgentCreateOrgSkillResponse409
from ...models.agent_create_org_skill_response_413 import AgentCreateOrgSkillResponse413
from ...models.agent_create_org_skill_response_422 import AgentCreateOrgSkillResponse422
from ...models.agent_create_org_skill_response_500 import AgentCreateOrgSkillResponse500
from ...models.agent_create_org_skill_response_502 import AgentCreateOrgSkillResponse502
from ...models.agent_create_org_skill_response_503 import AgentCreateOrgSkillResponse503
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
        "url": "/api/agent/skills/org",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AgentCreateOrgSkillResponse200.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = AgentCreateOrgSkillResponse400.from_dict(response.json()) if response.content else None

        return response_400

    if response.status_code == 401:
        response_401 = AgentCreateOrgSkillResponse401.from_dict(response.json()) if response.content else None

        return response_401

    if response.status_code == 403:
        response_403 = AgentCreateOrgSkillResponse403.from_dict(response.json()) if response.content else None

        return response_403

    if response.status_code == 409:
        response_409 = AgentCreateOrgSkillResponse409.from_dict(response.json()) if response.content else None

        return response_409

    if response.status_code == 413:
        response_413 = AgentCreateOrgSkillResponse413.from_dict(response.json()) if response.content else None

        return response_413

    if response.status_code == 422:
        response_422 = AgentCreateOrgSkillResponse422.from_dict(response.json()) if response.content else None

        return response_422

    if response.status_code == 500:
        response_500 = AgentCreateOrgSkillResponse500.from_dict(response.json()) if response.content else None

        return response_500

    if response.status_code == 502:
        response_502 = AgentCreateOrgSkillResponse502.from_dict(response.json()) if response.content else None

        return response_502

    if response.status_code == 503:
        response_503 = AgentCreateOrgSkillResponse503.from_dict(response.json()) if response.content else None

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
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
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
]:
    """Create an organizational skill

     Creates a skill that members of the organization can use.

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCreateOrgSkillResponse200 | AgentCreateOrgSkillResponse400 | AgentCreateOrgSkillResponse401 | AgentCreateOrgSkillResponse403 | AgentCreateOrgSkillResponse409 | AgentCreateOrgSkillResponse413 | AgentCreateOrgSkillResponse422 | AgentCreateOrgSkillResponse500 | AgentCreateOrgSkillResponse502 | AgentCreateOrgSkillResponse503]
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
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
    | None
):
    """Create an organizational skill

     Creates a skill that members of the organization can use.

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCreateOrgSkillResponse200 | AgentCreateOrgSkillResponse400 | AgentCreateOrgSkillResponse401 | AgentCreateOrgSkillResponse403 | AgentCreateOrgSkillResponse409 | AgentCreateOrgSkillResponse413 | AgentCreateOrgSkillResponse422 | AgentCreateOrgSkillResponse500 | AgentCreateOrgSkillResponse502 | AgentCreateOrgSkillResponse503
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
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
]:
    """Create an organizational skill

     Creates a skill that members of the organization can use.

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCreateOrgSkillResponse200 | AgentCreateOrgSkillResponse400 | AgentCreateOrgSkillResponse401 | AgentCreateOrgSkillResponse403 | AgentCreateOrgSkillResponse409 | AgentCreateOrgSkillResponse413 | AgentCreateOrgSkillResponse422 | AgentCreateOrgSkillResponse500 | AgentCreateOrgSkillResponse502 | AgentCreateOrgSkillResponse503]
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
    AgentCreateOrgSkillResponse200
    | AgentCreateOrgSkillResponse400
    | AgentCreateOrgSkillResponse401
    | AgentCreateOrgSkillResponse403
    | AgentCreateOrgSkillResponse409
    | AgentCreateOrgSkillResponse413
    | AgentCreateOrgSkillResponse422
    | AgentCreateOrgSkillResponse500
    | AgentCreateOrgSkillResponse502
    | AgentCreateOrgSkillResponse503
    | None
):
    """Create an organizational skill

     Creates a skill that members of the organization can use.

    Args:
        body (AgentScopedSkillCreateRequestContainsThePayloadForCreatingAPersonalOrOrganizationalS
            kill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCreateOrgSkillResponse200 | AgentCreateOrgSkillResponse400 | AgentCreateOrgSkillResponse401 | AgentCreateOrgSkillResponse403 | AgentCreateOrgSkillResponse409 | AgentCreateOrgSkillResponse413 | AgentCreateOrgSkillResponse422 | AgentCreateOrgSkillResponse500 | AgentCreateOrgSkillResponse502 | AgentCreateOrgSkillResponse503
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
