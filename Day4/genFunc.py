from Day4.decorator import self_def_decorator
@self_def_decorator
def countdown(n):
    while n > 0:
        yield n
        n -= 1
