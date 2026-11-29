from capture import run_and_capture


def noisy_add(a, b):
    print("adding")
    return a + b


def test_returns_the_result_and_the_printed_text():
    result, printed = run_and_capture(noisy_add, 2, 3)
    assert result == 5
    assert printed == "adding"