def valid_ticket(data):
    if not isinstance(data, dict):
        return False
    if set(data) != {'title', 'priority'}:
        return False

    title, priority = data['title'], data['priority']

    return (isinstance(title, str) and 1 <= len(title.strip()) <= 80
            and isinstance(priority, str)
            and priority in {'low', 'normal', 'high'})

cases = [
    ({'title': 'Printer request', 'priority': 'normal'}, True),
    ({'title': '  ', 'priority': 'low'}, False),
    ({'title': 'x' * 81, 'priority': 'low'}, False),
    ({'title': 'Valid', 'priority': 'urgent'}, False)
]

for i, (data, expected) in enumerate(cases, 1):
    actual = valid_ticket(data)
    print(i, actual, 'MATCH' if actual == expected else 'REVIEW')
