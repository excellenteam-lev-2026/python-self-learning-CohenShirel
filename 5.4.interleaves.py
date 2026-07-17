def interleaves(*iterables):
    """Interleave items from multiple iterables into one list."""
    if not iterables:
        return []

    iterators = [iter(iterable) for iterable in iterables]
    result = []

    while True:
        produced_anything = False
        for iterator in iterators:
            try:
                result.append(next(iterator))
                produced_anything = True
            except StopIteration:
                continue

        if not produced_anything:
            break

    return result


def generator_interleaves(*iterables):
    """Yield interleaved items from multiple iterables one by one."""
    if not iterables:
        return

    iterators = [iter(iterable) for iterable in iterables]

    while True:
        produced_anything = False
        for iterator in iterators:
            try:
                yield next(iterator)
                produced_anything = True
            except StopIteration:
                continue

        if not produced_anything:
            break


interleave = interleaves
generator_interleave = generator_interleaves


if __name__ == '__main__':
    print(interleaves('ab', [1, 2, 3], ('@', '%')))
    print(list(generator_interleaves('ab', [1, 2, 3], ('@', '%'))))
