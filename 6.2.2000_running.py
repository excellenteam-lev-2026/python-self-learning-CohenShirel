import time


def running_2000(function, *args, **kwargs):
    """Measure the runtime of a function call and return the elapsed time."""
    start_time = time.perf_counter()
    function(*args, **kwargs)
    end_time = time.perf_counter()
    return end_time - start_time


if __name__ == '__main__':
    print(running_2000(print, 'Hello'))
