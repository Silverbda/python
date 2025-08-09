# Ben Adams
# Lab 12 - Test file for Television class

import pytest
from television import Television


def test_init():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_power():
    tv = Television()
    tv.power()
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"
    tv.power()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_mute():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"  # muted
    tv.mute()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"  # unmuted


def test_channel_up():
    tv = Television()
    tv.power()
    tv.channel_up()
    assert str(tv) == "Power = True, Channel = 1, Volume = 0"
    tv.channel_up()
    tv.channel_up()
    tv.channel_up()  # wrap around
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"


def test_channel_down():
    tv = Television()
    tv.power()
    tv.channel_down()  # wrap around from min
    assert str(tv) == "Power = True, Channel = 3, Volume = 0"


def test_volume_up():
    tv = Television()
    tv.power()
    tv.volume_up()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"
    tv.volume_up()
    tv.volume_up()  # should stay at max volume (2)
    assert str(tv) == "Power = True, Channel = 0, Volume = 2"
    tv.mute()
    tv.volume_up()  # should unmute and stay at max
    assert str(tv) == "Power = True, Channel = 0, Volume = 2"


def test_volume_down():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    tv.volume_down()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"
    tv.volume_down()
    tv.volume_down()  # stay at min volume
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"
    tv.mute()
    tv.volume_down()  # should unmute and stay at min
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"
