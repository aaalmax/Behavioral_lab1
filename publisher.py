from publication import Publication
from factory import PublicationFactory


class Publisher:
    def __init__(self, name: str, factory: PublicationFactory):
        self._name = name
        self._factory = factory
    
    @property
    def name(self) -> str:
        return self._name
    
    def publish(self, pub_type: str, title: str, issue_number: int) -> Publication:
        publication = self._factory.create_publication(pub_type, title, issue_number)
        if publication is None:
            raise ValueError(f"Unknown publication type: {pub_type}")
        return publication

