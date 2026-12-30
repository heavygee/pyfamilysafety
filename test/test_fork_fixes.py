"""Behaviour downstream consumers depend on."""

from unittest.mock import AsyncMock

import pytest

from pyfamilysafety.authenticator import Authenticator
from pyfamilysafety.exceptions import Unauthorized


@pytest.mark.asyncio
async def test_failed_refresh_raises_unauthorized():
    auth = Authenticator()
    auth.refresh_token = "expired"
    auth._request_handler = AsyncMock(return_value={"status": 400, "json": {}})
    try:
        with pytest.raises(Unauthorized):
            await auth.perform_refresh()
    finally:
        await auth.close()


@pytest.mark.asyncio
async def test_close_is_safe_to_repeat():
    auth = Authenticator()
    await auth.close()
    await auth.close()
    assert auth.client_session.closed
