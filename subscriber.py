from typing import List
from publication import Publication
from strategy import IDeliveryStrategy


class Subscriber:
    def __init__(self, name: str, delivery_strategy: IDeliveryStrategy):
        self._name = name
        self._delivery_strategy = delivery_strategy
        self._received_publications: List[Publication] = []
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def delivery_strategy(self) -> IDeliveryStrategy:
        return self._delivery_strategy
    
    @property
    def received_publications(self) -> List[Publication]:
        return self._received_publications.copy()
    
    def update(self, publication: Publication) -> None:
        self._received_publications.append(publication)
        self._delivery_strategy.deliver(publication, self)

