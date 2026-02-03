# Variable type hint
age: int = 25  #hmne age variable ko as a int mark kar diya pehle hi taki mujhe age. likhne pe int ke sare function mujhe mile


# Function type hints
def greeting(name: str) -> str:
    return f"Hello, {name}!"
def sum(a:int, b:int)->int:
    return a+b

# Usage
print(greeting("Alice"))  # Output: Hello, Alice!
print(f"{sum(3,6)}")


# Advance type hints

from typing import List, Tuple, Dict, Union
# List of integers
numbers: List[int] = [1, 2, 3, 4, 5]
# Tuple of a string and an integer
person: Tuple[str, int] = ("Alice", 30)
# Dictionary with string keys and integer values
scores: Dict[str, int] = {"Alice": 90, "Bob": 85}
# Union type for variables that can hold multiple types
identifier: Union[int, str] = "ID123"
identifier = 12345 # Also valid