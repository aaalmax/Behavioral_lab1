from typing import Dict, List
from publication import Publication
from subscriber import Subscriber


class PostOffice:
    def __init__(self):
        self._subscriptions: Dict[str, List[Subscriber]] = {}
    
    def subscribe(self, subscriber: Subscriber, publication_title: str) -> None:
        if publication_title not in self._subscriptions:
            self._subscriptions[publication_title] = []
        
        if subscriber not in self._subscriptions[publication_title]:
            self._subscriptions[publication_title].append(subscriber)
    
    def unsubscribe(self, subscriber: Subscriber, publication_title: str) -> None:
        if publication_title in self._subscriptions:
            if subscriber in self._subscriptions[publication_title]:
                self._subscriptions[publication_title].remove(subscriber)
    
    def receive_publication(self, publication: Publication) -> None:
        title = publication.title
        if title in self._subscriptions:
            subscribers = self._subscriptions[title]
            for subscriber in subscribers:
                subscriber.update(publication)
    
    def get_subscribers_for(self, publication_title: str) -> List[Subscriber]:
        return self._subscriptions.get(publication_title, []).copy()

