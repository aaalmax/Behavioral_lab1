from abc import ABC, abstractmethod
from typing import Optional


class Publication(ABC):
    def __init__(self, title: str, issue_number: int):
        self._title = title
        self._issue_number = issue_number
    
    @property
    def title(self) -> str:
        return self._title
    
    @property
    def issue_number(self) -> int:
        return self._issue_number
    
    def __str__(self) -> str:
        return f"{self._title} #{self._issue_number}"
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(title='{self._title}', issue_number={self._issue_number})"


class Newspaper(Publication):
    def __init__(self, title: str, issue_number: int):
        super().__init__(title, issue_number)


class Magazine(Publication):
    def __init__(self, title: str, issue_number: int):
        super().__init__(title, issue_number)

