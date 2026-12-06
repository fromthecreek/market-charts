import matplotlib.pyplot as plt

import market_charts as mc


def _texts(fig):
    return [t.get_text() for t in fig.texts]


def test_default_credit_is_market_charts():
    fig, _ax = mc.figure("Title", "Subtitle", source="Source: test.")
    try:
        assert "market-charts" in _texts(fig)
        assert "Source: test." in _texts(fig)
    finally:
        plt.close(fig)


def test_credit_can_be_hidden_or_changed():
    fig, _ax = mc.figure("Title", credit="")
    try:
        assert "market-charts" not in _texts(fig)
    finally:
        plt.close(fig)
    fig, _ax = mc.figure("Title", credit="my-site")
    try:
        assert "my-site" in _texts(fig)
    finally:
        plt.close(fig)


def test_helpers_render(tmp_path):
    fig, ax = mc.figure("Columns", "Check", callouts=[("teal", "one"), ("red", "two")])
    mc.column(ax, ["A", "B"], [1.0, -2.0], colors=[mc.TEAL, mc.RED], labels=["1", "-2"])
    paths = mc.save(fig, "Columns", date="2026-12-06", outdir=str(tmp_path))
    assert paths and all(p.endswith(".png") for p in paths)
    assert (tmp_path / "2026_12_06_Columns.png").stat().st_size > 1000
