import pytest
from collections import Counter
from main import tokenize, count_frequencies, format_output


def test_tokenize_lowercase_and_extract():
    text = "Hello World! This is a test. Test, TEST."
    tokens = tokenize(text)
    assert tokens == ["hello", "world", "this", "is", "a", "test", "test", "test"]


def test_tokenize_underscore_and_numbers():
    text = "var_name 1234 count_2_"
    tokens = tokenize(text)
    assert "var_name" in tokens
    assert "1234" in tokens
    assert "count_2_" in tokens   # trailing underscore is part of token


def test_tokenize_empty_or_special():
    assert tokenize("") == []
    assert tokenize("!@#$%^&*()") == []


def test_count_frequencies():
    tokens = ["a", "b", "a", "c", "b", "a"]
    freq = count_frequencies(tokens)
    expected = Counter({"a": 3, "b": 2, "c": 1})
    assert freq == expected
    assert freq.most_common(1) == [("a", 3)]


def test_format_output_freq_default():
    counter = Counter({"hello": 3, "world": 2, "again": 2, "test": 1})
    output = format_output(counter)  # default sort_by="freq"
    lines = output.split("\n")
    # freq order: hello(3), then again and world (both 2, alphabetical), test(1)
    assert lines[0].startswith("hello")
    assert lines[1].startswith("again")
    assert lines[2].startswith("world")
    assert lines[3].startswith("test")


def test_format_output_alpha():
    counter = Counter({"banana": 2, "apple": 3})
    output = format_output(counter, sort_by="alpha")
    lines = output.split("\n")
    assert lines[0].startswith("apple")
    assert lines[1].startswith("banana")


def test_format_output_top_n():
    counter = Counter({"a": 5, "b": 4, "c": 3})
    output = format_output(counter, top_n=2)
    lines = output.split("\n")
    assert len(lines) == 2
    assert "a" in lines[0]
    assert "b" in lines[1]
    assert "c" not in output


def test_format_output_empty():
    counter = Counter()
    output = format_output(counter)
    assert output == "(no words found)\n"


def test_format_output_alignment():
    counter = Counter({"banana": 200, "apple": 10})
    output = format_output(counter, sort_by="alpha")
    lines = output.split("\n")
    # check that numbers appear right-aligned
    assert lines[0].rstrip().endswith("10")
    assert lines[1].rstrip().endswith("200")
    # both lines should contain the word and count separated by whitespace
    assert "apple" in lines[0] and "10" in lines[0]
    assert "banana" in lines[1] and "200" in lines[1]


def test_full_pipeline():
    text = "One one two two two three"
    tokens = tokenize(text)
    freq = count_frequencies(tokens)
    output = format_output(freq)
    lines = output.split("\n")
    assert lines[0].startswith("two")
    assert lines[1].startswith("one")
    assert lines[2].startswith("three")