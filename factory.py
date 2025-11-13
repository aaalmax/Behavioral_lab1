from typing import Optional
from publication import Publication, Newspaper, Magazine


class PublicationFactory:
    @staticmethod
    def create_publication(pub_type: str, title: str, issue_number: int) -> Optional[Publication]:
        if pub_type.lower() == "newspaper":
            return Newspaper(title, issue_number)
        elif pub_type.lower() == "magazine":
            return Magazine(title, issue_number)
        else:
            return None

