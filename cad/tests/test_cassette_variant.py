from sundae.parts import KEY_TOOLS, NOSE_VARIANTS, PRINTS, VARIANTS


def test_cassette_carries_two_tools():
    assert PRINTS["cassette"].tools == (3, 6)
    assert KEY_TOOLS["cassette"] == (3, 6)
    assert not PRINTS["cassette"].flipped


def test_nose_variants_reuse_the_geometry():
    assert set(NOSE_VARIANTS) <= set(VARIANTS)
    assert all(VARIANTS[k] == "cassette" for k in NOSE_VARIANTS)
    assert all(1 <= t <= 8 for t in NOSE_VARIANTS.values())
