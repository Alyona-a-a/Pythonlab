from Task5 import group_by_length

def test_cases():
    assert group_by_length(["sun", "moon", "x", "star", "sky", "mars"]) == {
        3: ["sun", "sky"],
        4: ["moon", "star", "mars"],
        1: ["x"],
    }
    assert group_by_length(["code", "data", "loop"]) == {4: ["code", "data", "loop"]}
    assert group_by_length([]) == {}
    assert group_by_length(["", "go", "ok", ""]) == {
        0: ["", ""],
        2: ["go", "ok"],
    }