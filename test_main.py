import pytest
from lexer import tokenize


def test_tokens():
    got = [(k, t) for k, t, _ in tokenize('if(a<=1.5) s="x\\"y"; /* c\n */')]
    assert ("OP", "<=") in got and ("NUMBER", "1.5") in got and ("STRING", '"x\\"y"') in got
    with pytest.raises(SyntaxError):
        list(tokenize("int @;"))
