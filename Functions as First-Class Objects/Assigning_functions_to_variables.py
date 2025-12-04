# ------------------------------------
""" Assigning functions to variables """ 
# ------------------------------------
"""
To kick us off we create a function that will add one to a number whenever it is called.
We'll then assign the function to a variable and use this variable to call the function.
"""
def plus_one(number):
    result = number + 1
    return result
add_one = plus_one
print(add_one(5),'\n')


# ----------------------------------------------
""" Defining functions inside other functions """
# ----------------------------------------------
"""
Defining functions inside other functions is a powerful feature in Python—and it's essential for building decorators. 
Let's look at another core idea: passing functions as arguments. 
This will bring us one step closer to writing decorators.
"""

def plus_one(number):
    def add_one(number):
        return number + 1
    
    result = add_one(number)
    return result

print(plus_one(4), '\n')

# -----------------------------------------------------
""" Passing functions as arguments to other functions """
# -----------------------------------------------------
"""
Functions can also be passed as parameters to other functions.
Let's illustrate that below.
"""

def plus_one(number):
    return number + 1

def function_call(func):
    number_to_add = 5
    return func(number_to_add)
           
print(function_call(plus_one), '\n')

# -----------------------------------------
""" Functions returning other functions """
# -----------------------------------------
"""
A function can also generate another function. 
We'll show that below using an example.
"""
def hello_func():
    def say_hi():
        return 'Hi'
    return say_hi

hello = hello_func()
print(hello(), '\n')

# ----------------------------------
""" Inner Functions and Closures """
# ----------------------------------
"""
Python allows a nested function to access the outer scope of the enclosing function. This is a critical concept in decorators, known as a closure.

A closure in Python is a function that remembers the environment in which it was created, even after that environment is no longer active. This means a nested function can "close over" variables from its enclosing scope and continue to use them.

Closures are essential for understanding decorators because decorators rely on the ability of a nested wrapper function to access and modify the state of the enclosing decorator function.

Example of a closure:
"""

def outer_function(message):
    def inner_function():
        print(f"Message from closure: {message}")
        
    return inner_function

closure_funtion = outer_function("Hello closure!")
closure_funtion()

# --------------------->
print('\n')
# --------------------->

"""
In this example:
inner_function is a closure because it accesses message,

a variable from its enclosing scope (outer_function).

Even though outer_function has finished executing,

inner_function retains access to message. """
# --------------------------------------------------------
""" 
When you create a decorator, the wrapper function (inside the decorator) is a closure.
It retains access to the function being decorated and any additional state or arguments defined in the decorator function.
For example:
"""

def decorater(func):
    def wrapper():
        print("Before the function Call!")
        func()
        print("After the function Call")
    return wrapper

@decorater
def greet_function():
    print("Hello")
    
greet_function()

# ----------
print('\n')
# ----------


# ------------------------------------
""" Creating Your First Decorator """
# ------------------------------------
"""
Now that you understand closures—the ability of a function to remember variables from its enclosing scope—we’re ready to create our first real decorator.
Closures are the secret sauce that allows decorators to work behind the scenes.
Let's go ahead and create a simple decorator that will convert a sentence to uppercase.
We do this by defining a wrapper inside an enclosed function.
As you can see it very similar to the function inside another function that we created earlier.
"""

def upperCaseDecorater(func):
    def wrapper():
        function = func() 
        make_upper_case = function.upper()
        return make_upper_case
    return wrapper

"""
Since our decorator takes a function as an argument,
we'll define a new function and pass it to the decorator.
We learned earlier that we could assign a function to a variable.
We'll use that trick to call our decorator function.
"""
def say_hi():
    return "hello world"
    
decorater = upperCaseDecorater(say_hi)
print(decorater())

# -----------
print('\n')
# -----------


"""
Using the @ syntax
However, Python provides a much easier way for us to apply decorators.
We simply use the @ symbol before the function we'd like to decorate.
Let's show that in practice below. 
"""
@upperCaseDecorater
def say_hello():
    return "abdul mannan asif"

print(say_hello(), '\n')


# ----------------------------------
""" Stacking Multiple Decorators """
# ----------------------------------
"""
Once you’re comfortable using the @ syntax for a single decorator,
you can take it a step further and stack multiple decorators on the same function.
Just keep in mind: the order matters! 
Below we'll define another decorator that splits the sentence into a list.
We'll then apply the uppercase_decorator and split_string decorator to a single function.
"""

import functools

def split_string(func):
    @functools.wraps(func)
    def wrapper():
        function = func()
        splitted_string = function.split()
        return splitted_string
    return wrapper

@split_string
@upperCaseDecorater
def greeting():
    return "abdul mannan asif"


print(greeting(), '\n')

# ---------------------------------------
""" Accepting Arguments in Decorators """
# ---------------------------------------
"""
So far, we’ve seen decorators that only wrap a function.
But what if you want to configure the decorator itself—like passing parameters into it?
That’s where decorator factories come in.
"""

def decorater_with_arguments(func):
    def wrapper_accepting_arguments(arg1, arg2):
        print(f"my Arguments are [ {arg1} , {arg2} ]")
        func(arg1 , arg2)
    return wrapper_accepting_arguments

@decorater_with_arguments
def countries(c1 , c2):
    print(f"Countries I love are [{c1} , {c2}]")
    
countries('Pakistan' , 'Turkey')


"""
My arguments are [Pakistan, Turkey] 
Countries I love are [Pakistan, Turkey]
Note: It's essential to ensure that the number of arguments in the decorator (arg1, arg2 in this example)
matches the number of arguments in the wrapped function (cities in this example).
This alignment is crucial to avoid errors and ensure proper functionality when using decorators with arguments.
"""

# ----------
print('\n')
# ----------



# --------------------------------------------------------
""" General-Purpose Decorators with *args and **kwargs """
# --------------------------------------------------------
"""
To define a general purpose decorator that can be applied to any function we use args and **kwargs.
args and **kwargs collect all positional and keyword arguments and stores them in the args and kwargs variables. 
args and kwargs allow us to pass as many arguments as we would like during function calls.
"""
def decorater_with_args_and_kwargs(func):
    def wrapper(*args, **kwargs):
        print(f"Positional arguments are:", args)
        print(f"Keyword arguments are", kwargs)
        func(*args, **kwargs)
        
    return wrapper

@decorater_with_args_and_kwargs
def function_with_no_arguments():
    print("No arguments Here!")
    
function_with_no_arguments()

# ----------
print('\n')
# ----------

"""
Let's see how we'd use the decorator using positional arguments.
"""
@decorater_with_args_and_kwargs
def function_with_PositionalArguments(a,b,c,d,e,f):
    print(a,b,c,d,e,f)
    
function_with_PositionalArguments(1,2,3,4,5,6)

# ----------
print('\n')
# ----------

"""
Here’s how you can pass keyword arguments to a decorated function:
"""


@decorater_with_args_and_kwargs
def function_with_KeywordArguments(**info):
    print(info)
    
info = {
    'name' : 'Abdul Mannan',
    'age' : 23,
    'city' : 'Lahore'
}

function_with_KeywordArguments(**info)

# ----------
print('\n')
# ----------

@decorater_with_args_and_kwargs
def function_with_keyword_arguments(**kwargs):
    print("This has Shown Keyword Arguments!: ", kwargs)
    
function_with_keyword_arguments(first_name = "Abdul", last_name = "Mannan", city = "Lahore")

# ----------
print('\n')
# ----------

def repeat(time):
    def decorater_repeat(func):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range (time):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorater_repeat

@repeat(3)
def greet(name):
    print(f"Hello, {name}")
    
greet("Abdul Mannan")


# ----------
print('\n')
# ----------

@repeat(5)
def greet_with_keyword_argument(name, **info):
    print(f"Hey! {name} , {info}")
    
info = {
    "Degree" : "BS-AI",
    "age" : 23,
    "city" : "Lahore"
}

greet_with_keyword_argument("Ali", **info)