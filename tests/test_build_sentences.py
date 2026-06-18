import pytest
import json
from build_sentences import (
    get_seven_letter_word,
    parse_json_from_file,
    choose_sentence_structure,
    get_pronoun,
    get_article,
    get_word,
    fix_agreement,
    build_sentence,
    structures
)

def test_get_seven_letter_word(mocker):
    mocker.patch("builtins.input", return_value="testing")
    assert get_seven_letter_word() == "TESTING"

def test_get_seven_letter_word_error(mocker):
    mocker.patch("builtins.input", return_value="short")

    with pytest.raises(ValueError):
        get_seven_letter_word()

def test_parse_json_from_file(tmp_path):
    file_path = tmp_path / "test.json"

    test_data = {"key": "value"}

    with open(file_path, "w") as f:
        json.dump(test_data, f)

    result = parse_json_from_file(file_path)

    assert result == test_data

def test_choose_sentence_structure():
    result = choose_sentence_structure()

    assert result in structures

def test_get_pronoun():
    result = get_pronoun()

    assert result in ["he", "she", "they", "I", "we"]

def test_get_article():
    result = get_article()

    assert result in ["a", "the"]

def test_get_word():
    words = ["apple", "banana", "carrot"]

    assert get_word("A", words) == "apple"
    assert get_word("B", words) == "banana"
    assert get_word("C", words) == "carrot"

def test_fix_agreement():
    # Rule 1
    sentence = ["he", "quickly", "run"]

    fix_agreement(sentence)

    assert sentence[2] == "runs"

    # Rule 2
    sentence = ["a", "big", "apple"]

    fix_agreement(sentence)

    assert sentence[0] == "an"

    # Rule 3
    sentence = ["the", "big", "dog", "quickly", "run"]

    fix_agreement(sentence)

    assert sentence[4] == "runs"

def test_build_sentence(mocker):
    mocker.patch("build_sentences.get_article", return_value="the")
    mocker.patch("build_sentences.get_pronoun", return_value="they")

    data = {
        "adjectives": ["big"] * 26,
        "nouns": ["dog"] * 26,
        "verbs": ["run"] * 26,
        "adverbs": ["quickly"] * 26,
        "prepositions": ["over"] * 26
    }

    structure = [
        "ART",
        "ADJ",
        "NOUN",
        "ADV",
        "VERB",
        "PREP",
        "ART",
        "ADJ",
        "NOUN"
    ]

    result = build_sentence("ABCDEFGHI", structure, data)

    assert isinstance(result, str)
    assert len(result) > 0

    result = build_sentence(
        "ABC",
        ["PRO", "ADV", "VERB"],
        data
    )

    assert isinstance(result, str)
    assert len(result) > 0