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
