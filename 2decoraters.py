def add_exclaim(func):
    def wrapper(name):
        print("1. add_exclaim wrapper start")
        result = func(name) + "!"
        print("5. add_exclaim wrapper end")
        return result
    return wrapper

def make_upper(func):
    def wrapper(name):
        print("2. make_upper wrapper start")
        result = func(name).upper()
        print("4. make_upper wrapper end")
        return result
    return wrapper

@add_exclaim
@make_upper
def greet(name):
    print("3   greet original ran")
    return f"10 Hello {name}"

output = greet("Rishi")
print("Final output:", output)