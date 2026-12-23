from splitter import split_bill

def test_shared_dishes_and_service_charge():
    items = [
        {"name": "Siu mai", "price": 600, "claimed_by": ["Amy", "Ben"]},
        {"name": "Har gow", "price": 900, "claimed_by": ["Chloe"]},
        {"name": "Broth", "price": 1500, "claimed_by": []},
    ]
    result = split_bill(items, 3300, ["Amy", "Ben", "Chloe"])
    assert result == {"Amy": 880, "Ben": 880, "Chloe": 1540}

def test_leftover_cent():
    items = [{"name": "Tea", "price": 1000, "claimed_by": []}]
    result = split_bill(items, 1000, ["Amy", "Ben", "Chloe"])
    assert sorted(result.values()) == [333, 333, 334]

def test_two_leftover_cents():
    items = [{"name": "Rice", "price": 200, "claimed_by": []}]
    result = split_bill(items, 200, ["Amy", "Ben", "Chloe"])
    assert sorted(result.values()) == [66, 67, 67]

