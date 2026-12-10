from typing import Optional, Union, Callable, TypeVar, Generic


"""
Creating functions to get a feel for how the typing library works as well as mypy
"""

# Union and Optional
def ingest(question: Union[int, str], pdf: Optional[str] = None) -> None:
    pass



# Callable
def output(func: Callable[[str, int], str]) -> str:
    return func("A", 1)


def apply_math(x: int, y: int, operation: Callable[[int, int], int]) -> int:
    return operation(x, y)

def add(a: int, b: int) -> int:
    return a + b

result = apply_math("five", 3, add)



# TypeVar & Generic

T = TypeVar('T')

class Box(Generic[T]):
    def __init__(self, content: T):
        self.content = content

    def get_content(self) -> T:
        return self.content

box = Box(123)
print(box.get_content())  

igbe = Box("box in Igbo")
print(igbe.get_content())  