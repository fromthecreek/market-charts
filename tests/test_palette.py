import market_charts as mc


def test_palette_constants():
    assert mc.MINT == "#9AEFDF"
    assert mc.TEAL == "#44C1C1"
    assert mc.NAVY == "#0F2A36"
    assert mc.GRAY == "#999999"
    assert mc.RED == "#F8130E"


def test_series_order_never_uses_red():
    assert mc.SERIES == [mc.NAVY, mc.TEAL, mc.MINT, mc.GRAY]
    assert mc.RED not in mc.SERIES


def test_filename_is_date_stamped():
    assert mc.filename("Bitcoin Price", date="2026-12-05") == "2026_12_05_Bitcoin_Price"
