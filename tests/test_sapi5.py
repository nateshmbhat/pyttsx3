import sys
from unittest.mock import Mock

import pytest

if sys.platform == "win32":
    from pyttsx3.drivers.sapi5 import SAPI5Driver


@pytest.mark.skipif(sys.platform != "win32", reason="SAPI5 is Windows-only")
@pytest.mark.parametrize(
    ("language", "expected"),
    [("409", "en-US"), ("409;9", "en-US"), ("804;4;7804", "zh-CN")],
)
def test_sapi5_uses_first_language_id(language, expected):
    token = Mock(Id="test-voice")
    token.GetDescription.return_value = "Test voice"
    attributes = {"Language": language, "Gender": "Female", "Age": "Adult"}
    token.GetAttribute.side_effect = attributes.__getitem__

    voice = SAPI5Driver._toVoice(token)
    assert voice.languages == [expected]
