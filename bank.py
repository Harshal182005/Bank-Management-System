# bank management system  

from abc import ABC, abstractmethod

class bank(ABC):
    @abstractmethod
    def display(self):
        pass