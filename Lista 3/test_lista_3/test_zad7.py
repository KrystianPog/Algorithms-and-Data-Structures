import os
import pytest

from zad_307 import check_parenthesis as html_check



@pytest.mark.parametrize("n", (0,1,2))
def test_good(n):
    with open(
        os.sep.join(["files", f"good{n}.html"]),
        "r",
    ) as f:
        text = f.read()
        assert html_check(text)
    # assert html_check(os.sep.join(["files", f"good{n}.html"]))

@pytest.mark.parametrize("n", (0,1,2))
def _test_bad(n):
    with open(
        os.sep.join(["files", f"bad{n}.html"]),
        "r",
    ) as f:
        text = f.read()
        assert not html_check(text)
    # ret = html_check(os.sep.join(["files", f"bad{n}.html"]))
    # assert not ret
