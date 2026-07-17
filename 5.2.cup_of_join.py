def cup_of_join(*lists, sep=None):
    """Join multiple lists into one list, optionally placing a separator."""
    if not lists:
        return None

    result = []
    for index, current_list in enumerate(lists):
        result.extend(current_list)
        if sep is not None and index < len(lists) - 1:
            result.append(sep)
        elif sep is not None:
            result.append(sep)

    return result


if __name__ == '__main__':
    print(cup_of_join([1, 2], ['a'], [True, False], sep='-'))
