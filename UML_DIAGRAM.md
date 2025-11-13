# UML-діаграма класів системи "Поштове відділення"

```mermaid
classDiagram
    class Publication {
        <<abstract>>
        -title: str
        -issue_number: int
        +title: str
        +issue_number: int
        +__str__()
        +__repr__()
    }
    
    class Newspaper {
        +__init__(title, issue_number)
    }
    
    class Magazine {
        +__init__(title, issue_number)
    }
    
    class PublicationFactory {
        <<Factory>>
        +create_publication(pub_type, title, issue_number) Publication
    }
    
    class Publisher {
        -name: str
        -factory: PublicationFactory
        +name: str
        +publish(pub_type, title, issue_number) Publication
    }
    
    class IDeliveryStrategy {
        <<interface>>
        <<Strategy>>
        +deliver(publication, subscriber)*
    }
    
    class StandardMailDeliveryStrategy {
        <<Strategy>>
        +deliver(publication, subscriber)
    }
    
    class ExpressMailDeliveryStrategy {
        <<Strategy>>
        +deliver(publication, subscriber)
    }
    
    class DigitalDeliveryStrategy {
        <<Strategy>>
        +deliver(publication, subscriber)
    }
    
    class Subscriber {
        <<Observer>>
        -name: str
        -delivery_strategy: IDeliveryStrategy
        -received_publications: List[Publication]
        +name: str
        +delivery_strategy: IDeliveryStrategy
        +received_publications: List[Publication]
        +update(publication)
    }
    
    class PostOffice {
        <<Subject>>
        -subscriptions: Dict[str, List[Subscriber]]
        +subscribe(subscriber, publication_title)
        +unsubscribe(subscriber, publication_title)
        +receive_publication(publication)
        +get_subscribers_for(publication_title) List[Subscriber]
    }
    
    Publication <|-- Newspaper
    Publication <|-- Magazine
    
    IDeliveryStrategy <|.. StandardMailDeliveryStrategy
    IDeliveryStrategy <|.. ExpressMailDeliveryStrategy
    IDeliveryStrategy <|.. DigitalDeliveryStrategy
    
    PostOffice --> Subscriber : notifies
    Subscriber --> IDeliveryStrategy : uses
    Subscriber --> Publication : receives
    
    Publisher --> PublicationFactory : uses
    PublicationFactory --> Publication : creates
    Publisher --> Publication : produces
    PostOffice --> Publication : receives
    
    note for PostOffice "Observer Pattern:\nSubject (PostOffice)\nnotifies Observers (Subscribers)\nwhen new publications arrive"
    
    note for PublicationFactory "Factory Method Pattern:\nEncapsulates creation logic\nfor Publication objects"
    
    note for IDeliveryStrategy "Strategy Pattern:\nEncapsulates delivery algorithms\nallows runtime strategy selection"
```

## Легенда

- **Observer Pattern**: PostOffice (Subject) сповіщає Subscriber (Observer) про нові надходження
- **Factory Method Pattern**: PublicationFactory створює об'єкти Publication без прив'язки до конкретних класів
- **Strategy Pattern**: IDeliveryStrategy та його реалізації інкапсулюють різні алгоритми доставки

## Типи зв'язків

- **Успадкування** (inheritance): `Publication <|-- Newspaper`, `Publication <|-- Magazine`
- **Реалізація інтерфейсу** (implements): `IDeliveryStrategy <|.. StandardMailDeliveryStrategy`
- **Асоціація** (association): `PostOffice --> Subscriber`, `Subscriber --> IDeliveryStrategy`
- **Композиція** (composition): `Subscriber --> Publication`, `PostOffice --> Publication`

