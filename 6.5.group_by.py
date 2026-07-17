def group_by(function, iterable):
    """Group items by the value returned by function."""
    grouped_values = {}

    for item in iterable:
        key = function(item)
        grouped_values.setdefault(key, []).append(item)

    return grouped_values


if __name__ == '__main__':
    print(group_by(len, ['hi', 'bye', 'yo', 'try']))
