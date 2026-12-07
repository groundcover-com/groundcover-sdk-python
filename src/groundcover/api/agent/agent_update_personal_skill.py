from __future__ import annotations

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.agent_skill_content_contains_the_editable_content_of_a_skill import (
    AgentSkillContentContainsTheEditableContentOfASkill,
)
from ...models.agent_update_personal_skill_response_200 import AgentUpdatePersonalSkillResponse200
from ...models.agent_update_personal_skill_response_400 import AgentUpdatePersonalSkillResponse400
from ...models.agent_update_personal_skill_response_401 import AgentUpdatePersonalSkillResponse401
from ...models.agent_update_personal_skill_response_403 import AgentUpdatePersonalSkillResponse403
from ...models.agent_update_personal_skill_response_404 import AgentUpdatePersonalSkillResponse404
from ...models.agent_update_personal_skill_response_409 import AgentUpdatePersonalSkillResponse409
from ...models.agent_update_personal_skill_response_413 import AgentUpdatePersonalSkillResponse413
from ...models.agent_update_personal_skill_response_422 import AgentUpdatePersonalSkillResponse422
from ...models.agent_update_personal_skill_response_500 import AgentUpdatePersonalSkillResponse500
from ...models.agent_update_personal_skill_response_502 import AgentUpdatePersonalSkillResponse502
from ...models.agent_update_personal_skill_response_503 import AgentUpdatePersonalSkillResponse503
from ..._generated_types import Response


def _get_kwargs(
    skill_id: str,
    *,
    body: AgentSkillContentContainsTheEditableContentOfASkill,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/agent/skills/personal/{skill_id}".format(
            skill_id=quote(str(skill_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
    | None
):
    if response.status_code == 200:
        response_200 = AgentUpdatePersonalSkillResponse200.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = AgentUpdatePersonalSkillResponse400.from_dict(response.json()) if response.content else None

        return response_400

    if response.status_code == 401:
        response_401 = AgentUpdatePersonalSkillResponse401.from_dict(response.json()) if response.content else None

        return response_401

    if response.status_code == 403:
        response_403 = AgentUpdatePersonalSkillResponse403.from_dict(response.json()) if response.content else None

        return response_403

    if response.status_code == 404:
        response_404 = AgentUpdatePersonalSkillResponse404.from_dict(response.json()) if response.content else None

        return response_404

    if response.status_code == 409:
        response_409 = AgentUpdatePersonalSkillResponse409.from_dict(response.json()) if response.content else None

        return response_409

    if response.status_code == 413:
        response_413 = AgentUpdatePersonalSkillResponse413.from_dict(response.json()) if response.content else None

        return response_413

    if response.status_code == 422:
        response_422 = AgentUpdatePersonalSkillResponse422.from_dict(response.json()) if response.content else None

        return response_422

    if response.status_code == 500:
        response_500 = AgentUpdatePersonalSkillResponse500.from_dict(response.json()) if response.content else None

        return response_500

    if response.status_code == 502:
        response_502 = AgentUpdatePersonalSkillResponse502.from_dict(response.json()) if response.content else None

        return response_502

    if response.status_code == 503:
        response_503 = AgentUpdatePersonalSkillResponse503.from_dict(response.json()) if response.content else None

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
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
    body: AgentSkillContentContainsTheEditableContentOfASkill,
) -> Response[
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
]:
    """Update the caller's personal skill

    Args:
        skill_id (str):
        body (AgentSkillContentContainsTheEditableContentOfASkill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentUpdatePersonalSkillResponse200 | AgentUpdatePersonalSkillResponse400 | AgentUpdatePersonalSkillResponse401 | AgentUpdatePersonalSkillResponse403 | AgentUpdatePersonalSkillResponse404 | AgentUpdatePersonalSkillResponse409 | AgentUpdatePersonalSkillResponse413 | AgentUpdatePersonalSkillResponse422 | AgentUpdatePersonalSkillResponse500 | AgentUpdatePersonalSkillResponse502 | AgentUpdatePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        skill_id=skill_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentSkillContentContainsTheEditableContentOfASkill,
) -> (
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
    | None
):
    """Update the caller's personal skill

    Args:
        skill_id (str):
        body (AgentSkillContentContainsTheEditableContentOfASkill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentUpdatePersonalSkillResponse200 | AgentUpdatePersonalSkillResponse400 | AgentUpdatePersonalSkillResponse401 | AgentUpdatePersonalSkillResponse403 | AgentUpdatePersonalSkillResponse404 | AgentUpdatePersonalSkillResponse409 | AgentUpdatePersonalSkillResponse413 | AgentUpdatePersonalSkillResponse422 | AgentUpdatePersonalSkillResponse500 | AgentUpdatePersonalSkillResponse502 | AgentUpdatePersonalSkillResponse503
    """

    return sync_detailed(
        skill_id=skill_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentSkillContentContainsTheEditableContentOfASkill,
) -> Response[
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
]:
    """Update the caller's personal skill

    Args:
        skill_id (str):
        body (AgentSkillContentContainsTheEditableContentOfASkill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentUpdatePersonalSkillResponse200 | AgentUpdatePersonalSkillResponse400 | AgentUpdatePersonalSkillResponse401 | AgentUpdatePersonalSkillResponse403 | AgentUpdatePersonalSkillResponse404 | AgentUpdatePersonalSkillResponse409 | AgentUpdatePersonalSkillResponse413 | AgentUpdatePersonalSkillResponse422 | AgentUpdatePersonalSkillResponse500 | AgentUpdatePersonalSkillResponse502 | AgentUpdatePersonalSkillResponse503]
    """

    kwargs = _get_kwargs(
        skill_id=skill_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    skill_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentSkillContentContainsTheEditableContentOfASkill,
) -> (
    AgentUpdatePersonalSkillResponse200
    | AgentUpdatePersonalSkillResponse400
    | AgentUpdatePersonalSkillResponse401
    | AgentUpdatePersonalSkillResponse403
    | AgentUpdatePersonalSkillResponse404
    | AgentUpdatePersonalSkillResponse409
    | AgentUpdatePersonalSkillResponse413
    | AgentUpdatePersonalSkillResponse422
    | AgentUpdatePersonalSkillResponse500
    | AgentUpdatePersonalSkillResponse502
    | AgentUpdatePersonalSkillResponse503
    | None
):
    """Update the caller's personal skill

    Args:
        skill_id (str):
        body (AgentSkillContentContainsTheEditableContentOfASkill):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentUpdatePersonalSkillResponse200 | AgentUpdatePersonalSkillResponse400 | AgentUpdatePersonalSkillResponse401 | AgentUpdatePersonalSkillResponse403 | AgentUpdatePersonalSkillResponse404 | AgentUpdatePersonalSkillResponse409 | AgentUpdatePersonalSkillResponse413 | AgentUpdatePersonalSkillResponse422 | AgentUpdatePersonalSkillResponse500 | AgentUpdatePersonalSkillResponse502 | AgentUpdatePersonalSkillResponse503
    """

    return (
        await asyncio_detailed(
            skill_id=skill_id,
            client=client,
            body=body,
        )
    ).parsed
