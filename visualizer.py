from abc import ABC, abstractmethod

class Visualizer(ABC):
    @abstractmethod
    def __init__(self, flock) -> None: ...

    @abstractmethod
    def start(self) -> None:
        """ Begin rendering. Owns the loop internally """
        ...

    @abstractmethod
    def close(self) -> None: ...
