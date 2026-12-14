def neutralize(value):
    text=str(value)
    return "'" + text if text and (text[0] in "=+-@" or ord(text[0]) in (9,13)) else text

def test_csv_formula_prefixes_are_neutralized():
    for prefix in ("=", "+", "-", "@", chr(9), chr(13)):
        assert neutralize(prefix + "1").startswith("'")
    assert neutralize("EMP-001") == "EMP-001"
