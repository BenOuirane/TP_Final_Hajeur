def placeholder_should_be(element, expected_value):
    assert element.get_attribute('placeholder') == expected_value

def message_should_be(element, expected_value):
    assert element.text == expected_value

