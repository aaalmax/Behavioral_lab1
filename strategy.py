from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from publication import Publication
    from subscriber import Subscriber


class IDeliveryStrategy(ABC):
    @abstractmethod
    def deliver(self, publication: 'Publication', subscriber: 'Subscriber') -> None:
        pass


class StandardMailDeliveryStrategy(IDeliveryStrategy):
    def deliver(self, publication: 'Publication', subscriber: 'Subscriber') -> None:
        pass


class ExpressMailDeliveryStrategy(IDeliveryStrategy):
    def deliver(self, publication: 'Publication', subscriber: 'Subscriber') -> None:
        pass


class DigitalDeliveryStrategy(IDeliveryStrategy):
    def deliver(self, publication: 'Publication', subscriber: 'Subscriber') -> None:
        pass

