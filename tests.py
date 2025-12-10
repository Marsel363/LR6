import purchase_analyzer as pa


def test_valid_line():
    rec = pa.parse_line("2025-01-01;food;apple;10;2")
    assert rec["total"] == 20


def test_bad_line():
    assert pa.parse_line("broken;line") is None


def test_read_and_error(tmp_path):
    text = """2025-01-01;food;apple;10;2
broken;line
2025-01-02;tech;mouse;100;1
"""
    path = tmp_path / "data.txt"
    path.write_text(text)

    purchases = pa.read_purchases(path)
    errors = pa.count_errors(path)

    assert len(purchases) == 2
    assert errors == 1


def test_total():
    data = [
        {"total": 10},
        {"total": 5},
        {"total": 3},
    ]
    assert pa.total_spent(data) == 18


def test_category():
    data = [
        {"category": "a", "total": 10},
        {"category": "b", "total": 5},
        {"category": "a", "total": 3},
    ]
    assert pa.spent_by_category(data) == {"a": 13, "b": 5}


def test_top_n():
    data = [
        {"total": 10},
        {"total": 50},
        {"total": 20},
        {"total": 5},
    ]
    top = pa.top_n_expensive(data, 2)
    assert [x["total"] for x in top] == [50, 20]
