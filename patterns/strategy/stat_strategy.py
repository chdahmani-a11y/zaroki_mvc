from abc import ABC, abstractmethod

class StatStrategy(ABC):
    @abstractmethod
    def compute(self, members):
        pass
