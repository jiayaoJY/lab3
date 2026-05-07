import lab2.bmi as bmi

def test_bmi_normal_weight():
    height = 1.73
    weight = 57
    results = bmi.calculate_bmi(height, weight)
    assert results == 0

def test_bmi_over_weight():
    height = 1.73
    weight = 80
    results = bmi.calculate_bmi(height, weight)
    assert results == 1

def test_bmi_under_weight():
    height = 1.73
    weight = 50
    results = bmi.calculate_bmi(height, weight)
    assert results == -1