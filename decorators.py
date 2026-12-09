import time
def measure_time(func):
    def wrapper(*args):
        starting=time.perf_counter()
        func(*args)
        print(f"Time taken by {func.__name__} is",time.perf_counter()-starting)
    return wrapper

@measure_time
def greet(name):
    print(f"hello {name}")

## IT CAN ALSO BE CALLED AS
# temp=measure_time(greet)
# temp("Swochhanda")

#Example

def validate_input(datatype):
    def outer(func):
        def inner(*args):
            if type(args)==datatype:
                return func(*args)   #  Here, execute the original function and return its result to the caller.(Needed if the function returns soemthing)
                # func(*args)          #  # Here, execute the original function but don't return its result to the caller.
            else:
                print("The datatype is not valid")
        return inner
    return outer


@validate_input(int)
def square(num):
    return(num**2)

print(square(2))
