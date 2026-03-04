import pytest

from translation.nllb_translate import _map_langs


def test_map_langs_ok():
    assert _map_langs("es", "en") == ("spa_Latn", "eng_Latn")


def test_map_langs_bad():
    with pytest.raises(ValueError):
        _map_langs("fr", "en")
