from nexus_calc.statistics.analysis import describe


def test_statistics():
    result = describe([1, 2, 3, 4, 5])
    assert result["mean"] == 3
    assert result["count"] == 5
