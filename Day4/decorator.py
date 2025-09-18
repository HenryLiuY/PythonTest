def self_def_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before invoke func")
        result = func(*args, **kwargs)
        print("After invoke func")
        return result
    return wrapper

