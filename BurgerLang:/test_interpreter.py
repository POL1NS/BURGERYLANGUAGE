import pytest
from burgerlang import run_burgerlang


def test_basic_output():
    program = """
A | СОЛЬ(65) ЧЕК(+)
--------------------------------
"""
    result = run_burgerlang(program)
    assert result == "A"


def test_increment():
    program = """
A | КУПОН(+) СОЛЬ(65) СОЛЬ(+) ЧЕК(+)
--------------------------------
"""
    result = run_burgerlang(program, input_data="A")
    assert result == "B"


def test_hello_world():
    program = """
H | СОЛЬ(72) ЧЕК(+)
E | СОЛЬ(69) ЧЕК(+)
--------------------------------
"""
    result = run_burgerlang(program)
    assert result == "HE"


def test_loop():
    program = """
A | СОЛЬ(3) СБОРКА(+) СОЛЬ(-) ЧЕК(42) СБОРКА(-)
--------------------------------
"""
    result = run_burgerlang(program)
    assert result == "***"


def test_find_existing():
    program = """
--------------------------------
find_"БИГ ТЕЙСТИ"
--------------------------------
"""
    result = run_burgerlang(program)

    assert "БИГ ТЕЙСТИ" in result
    assert "Калории" in result
    assert "850" in result


def test_find_missing():
    program = """
--------------------------------
find_"НЕСУЩЕСТВУЮЩИЙ"
--------------------------------
"""
    result = run_burgerlang(program)

    assert "не найден" in result.lower()


def test_mixed_program():
    program = """
A | СОЛЬ(72) ЧЕК(+)
--------------------------------
find_"ЧИЗБУРГЕР"
--------------------------------
"""
    result = run_burgerlang(program)

    assert "H" in result or "БИГ" in result