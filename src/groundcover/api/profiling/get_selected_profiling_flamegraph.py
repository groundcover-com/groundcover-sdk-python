from __future__ import annotations

from http import HTTPStatus
from typing import Any

import httpx

from ... import _generated_errors as errors
from ..._generated_client import AuthenticatedClient, Client
from ...models.get_selected_profiling_flamegraph_response_400 import GetSelectedProfilingFlamegraphResponse400
from ...models.get_selected_profiling_flamegraph_response_404 import GetSelectedProfilingFlamegraphResponse404
from ...models.get_selected_profiling_flamegraph_response_422 import GetSelectedProfilingFlamegraphResponse422
from ...models.get_selected_profiling_flamegraph_response_500 import GetSelectedProfilingFlamegraphResponse500
from ...models.get_selected_profiling_flamegraph_response_504 import GetSelectedProfilingFlamegraphResponse504
from ...models.profiling_flamegraph_response import ProfilingFlamegraphResponse
from ...models.selected_flamegraph_request_selects_exact_timeline_recordings_within_the_usual_scoped_query import (
    SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
)
from ..._generated_types import Response


def _get_kwargs(
    *,
    body: SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/profiling/v1/flamegraph",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
    | None
):
    if response.status_code == 200:
        response_200 = ProfilingFlamegraphResponse.from_dict(response.json()) if response.content else None

        return response_200

    if response.status_code == 400:
        response_400 = (
            GetSelectedProfilingFlamegraphResponse400.from_dict(response.json()) if response.content else None
        )

        return response_400

    if response.status_code == 404:
        response_404 = (
            GetSelectedProfilingFlamegraphResponse404.from_dict(response.json()) if response.content else None
        )

        return response_404

    if response.status_code == 422:
        response_422 = (
            GetSelectedProfilingFlamegraphResponse422.from_dict(response.json()) if response.content else None
        )

        return response_422

    if response.status_code == 500:
        response_500 = (
            GetSelectedProfilingFlamegraphResponse500.from_dict(response.json()) if response.content else None
        )

        return response_500

    if response.status_code == 504:
        response_504 = (
            GetSelectedProfilingFlamegraphResponse504.from_dict(response.json()) if response.content else None
        )

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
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
    body: SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
) -> Response[
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
]:
    """Fold selected timeline recordings without including other captures in their time window.

    Args:
        body (SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSelectedProfilingFlamegraphResponse400 | GetSelectedProfilingFlamegraphResponse404 | GetSelectedProfilingFlamegraphResponse422 | GetSelectedProfilingFlamegraphResponse500 | GetSelectedProfilingFlamegraphResponse504 | ProfilingFlamegraphResponse]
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
    body: SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
) -> (
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
    | None
):
    """Fold selected timeline recordings without including other captures in their time window.

    Args:
        body (SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSelectedProfilingFlamegraphResponse400 | GetSelectedProfilingFlamegraphResponse404 | GetSelectedProfilingFlamegraphResponse422 | GetSelectedProfilingFlamegraphResponse500 | GetSelectedProfilingFlamegraphResponse504 | ProfilingFlamegraphResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
) -> Response[
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
]:
    """Fold selected timeline recordings without including other captures in their time window.

    Args:
        body (SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSelectedProfilingFlamegraphResponse400 | GetSelectedProfilingFlamegraphResponse404 | GetSelectedProfilingFlamegraphResponse422 | GetSelectedProfilingFlamegraphResponse500 | GetSelectedProfilingFlamegraphResponse504 | ProfilingFlamegraphResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery,
) -> (
    GetSelectedProfilingFlamegraphResponse400
    | GetSelectedProfilingFlamegraphResponse404
    | GetSelectedProfilingFlamegraphResponse422
    | GetSelectedProfilingFlamegraphResponse500
    | GetSelectedProfilingFlamegraphResponse504
    | ProfilingFlamegraphResponse
    | None
):
    """Fold selected timeline recordings without including other captures in their time window.

    Args:
        body (SelectedFlamegraphRequestSelectsExactTimelineRecordingsWithinTheUsualScopedQuery):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSelectedProfilingFlamegraphResponse400 | GetSelectedProfilingFlamegraphResponse404 | GetSelectedProfilingFlamegraphResponse422 | GetSelectedProfilingFlamegraphResponse500 | GetSelectedProfilingFlamegraphResponse504 | ProfilingFlamegraphResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
