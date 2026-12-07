from __future__ import annotations

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.agent_delete_org_skill_response_200 import AgentDeleteOrgSkillResponse200
from ...models.agent_delete_org_skill_response_400 import AgentDeleteOrgSkillResponse400
from ...models.agent_delete_org_skill_response_401 import AgentDeleteOrgSkillResponse401
from ...models.agent_delete_org_skill_response_403 import AgentDeleteOrgSkillResponse403
from ...models.agent_delete_org_skill_response_404 import AgentDeleteOrgSkillResponse404
from ...models.agent_delete_org_skill_response_500 import AgentDeleteOrgSkillResponse500
from ...models.agent_delete_org_skill_response_502 import AgentDeleteOrgSkillResponse502
from ...models.agent_delete_org_skill_response_503 import AgentDeleteOrgSkillResponse503
from ..._generated_types import Response


def _get_kwargs(
    skill_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/agent/skills/org/{skill_id}".format(
            skill_id=quote(str(skill_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AgentDeleteOrgSkillResponse200.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = AgentDeleteOrgSkillResponse400.from_dict(response.json()) if response.content else None

        return response_400

    if response.status_code == 401:
        response_401 = AgentDeleteOrgSkillResponse401.from_dict(response.json()) if response.content else None

        return response_401

    if response.status_code == 403:
        response_403 = AgentDeleteOrgSkillResponse403.from_dict(response.json()) if response.content else None

        return response_403

    if response.status_code == 404:
        response_404 = AgentDeleteOrgSkillResponse404.from_dict(response.json()) if response.content else None

        return response_404

    if response.status_code == 500:
        response_500 = AgentDeleteOrgSkillResponse500.from_dict(response.json()) if response.content else None

        return response_500

    if response.status_code == 502:
        response_502 = AgentDeleteOrgSkillResponse502.from_dict(response.json()) if response.content else None

        return response_502

    if response.status_code == 503:
        response_503 = AgentDeleteOrgSkillResponse503.from_dict(response.json()) if response.content else None

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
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
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
]:
    """Delete an organizational skill

     Deletes the shared skill for everyone in the organization.

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDeleteOrgSkillResponse200 | AgentDeleteOrgSkillResponse400 | AgentDeleteOrgSkillResponse401 | AgentDeleteOrgSkillResponse403 | AgentDeleteOrgSkillResponse404 | AgentDeleteOrgSkillResponse500 | AgentDeleteOrgSkillResponse502 | AgentDeleteOrgSkillResponse503]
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
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
    | None
):
    """Delete an organizational skill

     Deletes the shared skill for everyone in the organization.

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDeleteOrgSkillResponse200 | AgentDeleteOrgSkillResponse400 | AgentDeleteOrgSkillResponse401 | AgentDeleteOrgSkillResponse403 | AgentDeleteOrgSkillResponse404 | AgentDeleteOrgSkillResponse500 | AgentDeleteOrgSkillResponse502 | AgentDeleteOrgSkillResponse503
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
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
]:
    """Delete an organizational skill

     Deletes the shared skill for everyone in the organization.

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentDeleteOrgSkillResponse200 | AgentDeleteOrgSkillResponse400 | AgentDeleteOrgSkillResponse401 | AgentDeleteOrgSkillResponse403 | AgentDeleteOrgSkillResponse404 | AgentDeleteOrgSkillResponse500 | AgentDeleteOrgSkillResponse502 | AgentDeleteOrgSkillResponse503]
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
    AgentDeleteOrgSkillResponse200
    | AgentDeleteOrgSkillResponse400
    | AgentDeleteOrgSkillResponse401
    | AgentDeleteOrgSkillResponse403
    | AgentDeleteOrgSkillResponse404
    | AgentDeleteOrgSkillResponse500
    | AgentDeleteOrgSkillResponse502
    | AgentDeleteOrgSkillResponse503
    | None
):
    """Delete an organizational skill

     Deletes the shared skill for everyone in the organization.

    Args:
        skill_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentDeleteOrgSkillResponse200 | AgentDeleteOrgSkillResponse400 | AgentDeleteOrgSkillResponse401 | AgentDeleteOrgSkillResponse403 | AgentDeleteOrgSkillResponse404 | AgentDeleteOrgSkillResponse500 | AgentDeleteOrgSkillResponse502 | AgentDeleteOrgSkillResponse503
    """

    return (
        await asyncio_detailed(
            skill_id=skill_id,
            client=client,
        )
    ).parsed
