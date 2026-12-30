from types import SimpleNamespace

import pytest

from discord import ChannelType, PartialMessage


def test_partial_message_accepts_group_channel():
    state = object()
    channel = SimpleNamespace(type=ChannelType.group, id=456, _state=state)
    msg = PartialMessage(channel=channel, id=123)  # type: ignore[arg-type]

    assert msg.channel is channel
    assert msg.id == 123
    assert msg.guild is None
    assert msg.guild_id is None
    assert msg.jump_url == 'https://discord.com/channels/@me/456/123'


def test_partial_message_rejects_unsupported_channel_type():
    channel = SimpleNamespace(type=ChannelType.category, id=456, _state=object())
    with pytest.raises(TypeError, match='GroupChannel'):
        PartialMessage(channel=channel, id=123)  # type: ignore[arg-type]
