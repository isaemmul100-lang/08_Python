from dataclasses import dataclass

# @dataclass : __init__ 같은 기본 메서드를 자동으로 만들어 줌

@ dataclass
class Todo:
    id: int
    task: str
    completed: bool = False