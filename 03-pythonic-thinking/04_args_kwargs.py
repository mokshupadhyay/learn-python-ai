"""*args and **kwargs. Run: python3 04_args_kwargs.py"""

def describe(*args, **kwargs):
    print("Positional (*args):", args)
    print("Keyword (**kwargs):", kwargs)

describe(1, 2, 3, name="Alice", city="Delhi")

def multiply(a, b, *more):
    product = a * b
    for n in more:
        product *= n
    return product

print("\nmultiply(2, 3, 4, 5) =", multiply(2, 3, 4, 5))

# Unpacking when calling
nums = [2, 3]
opts = {"name": "Bob", "age": 30}
describe(*nums, **opts)

def merge_configs(defaults, **overrides):
    config = {**defaults, **overrides}
    return config

base = {"debug": False, "port": 8000}
print("\nmerged config:", merge_configs(base, debug=True, port=3000))
