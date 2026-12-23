def split_bill(items, total, friends):
    """All money is in whole cents. Returns {name: amount_owed}."""
    
    raw = {name: 0 for name in friends}

    for item in items:
        sharers = item['claimed_by'] or friends
        portion = item['price'] / len(sharers)
        for name in sharers:
            raw[name] += portion
    subtotal = sum(raw.values())
    scale = total/subtotal

    exact = {}
    for name in friends:
        exact[name] = raw[name] * scale

    owes = {}
    for name in friends:
        owes[name] = int(exact[name])
    
    leftover = total - sum(owes.values())
    for name in friends[:leftover]:
        owes[name] += 1
    

    return owes
