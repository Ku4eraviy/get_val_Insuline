from utils import dict

def test_dict():
    assert dict.get_val({"name": "insuline",
                         "age": "1000-7",
                         "color": "NIGGER"},"color") == "NIGGER"
    assert dict.get_val({"name": "insuline",
                         "age": "1000-7",
                         "color": "NIGGER"}, "surname") == []
