import pytest

from library import first_sentence, split_front_matter


def test_split_front_matter_valid():
    meta, body = split_front_matter("---\nname: demo\ndescription: Demo skill.\n---\n# Demo\n")
    assert meta == {"name": "demo", "description": "Demo skill."}
    assert body == "# Demo\n"


def test_split_front_matter_without_trailing_newline():
    meta, body = split_front_matter("---\nname: demo\n---")
    assert meta == {"name": "demo"}
    assert body == ""


def test_split_front_matter_crlf():
    meta, body = split_front_matter("---\r\nname: demo\r\n---\r\nBody\r\n")
    assert meta == {"name": "demo"}
    assert body == "Body\r\n"


def test_split_front_matter_bom():
    meta, body = split_front_matter("\ufeff---\nname: demo\n---\nBody\n")
    assert meta == {"name": "demo"}
    assert body == "Body\n"


@pytest.mark.parametrize(
    "text",
    [
        "no front matter here\n",
        "---\nname: demo\n",
        "name: demo\n---\nbody\n",
    ],
)
def test_split_front_matter_missing(text):
    with pytest.raises(ValueError, match="missing YAML front matter"):
        split_front_matter(text)


def test_split_front_matter_invalid_yaml():
    with pytest.raises(ValueError, match="not valid YAML"):
        split_front_matter("---\nname: [broken\n---\nbody\n")


@pytest.mark.parametrize(
    "text",
    [
        "---\n- one\n- two\n---\nbody\n",
        "---\njust a string\n---\nbody\n",
    ],
)
def test_split_front_matter_non_mapping(text):
    with pytest.raises(ValueError, match="must be a YAML mapping"):
        split_front_matter(text)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello world. Next one.", "Hello world."),
        ("Only a phrase", "Only a phrase"),
        ("  Spaced out. More.", "Spaced out."),
        ("Question? Answer.", "Question?"),
        ("Wow! Then this.", "Wow!"),
        ("Version 1.2 is out. Next.", "Version 1.2 is out."),
        ("First.\nSecond.", "First."),
        ("Ends with dot.", "Ends with dot."),
        ("", ""),
    ],
)
def test_first_sentence(text, expected):
    assert first_sentence(text) == expected
