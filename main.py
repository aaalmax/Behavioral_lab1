from post_office import PostOffice
from subscriber import Subscriber
from publisher import Publisher
from factory import PublicationFactory
from strategy import StandardMailDeliveryStrategy, ExpressMailDeliveryStrategy, DigitalDeliveryStrategy


def print_separator(title: str):
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)


def main():
    print_separator("НАЛАШТУВАННЯ СИСТЕМИ")
    
    factory = PublicationFactory()
    post_office = PostOffice()
    
    standard_strategy = StandardMailDeliveryStrategy()
    express_strategy = ExpressMailDeliveryStrategy()
    digital_strategy = DigitalDeliveryStrategy()
    
    subscriber1 = Subscriber("Іван Петренко", standard_strategy)
    subscriber2 = Subscriber("Марія Коваленко", digital_strategy)
    subscriber3 = Subscriber("Олександр Сидоренко", express_strategy)
    
    print(f"Створено поштове відділення")
    print(f"Створено передплатників:")
    print(f"  - {subscriber1.name} (стандартна доставка)")
    print(f"  - {subscriber2.name} (цифрова доставка)")
    print(f"  - {subscriber3.name} (експрес-доставка)")
    
    print_separator("ДЕНЬ 1: РЕЄСТРАЦІЯ ПЕРЕДПЛАТНИКІВ")
    
    post_office.subscribe(subscriber1, "Kyiv Post")
    post_office.subscribe(subscriber2, "Vogue")
    post_office.subscribe(subscriber3, "Kyiv Post")
    post_office.subscribe(subscriber3, "Vogue")
    
    print("Підписки оформлено:")
    print(f"  - {subscriber1.name} підписався на 'Kyiv Post'")
    print(f"  - {subscriber2.name} підписалася на 'Vogue'")
    print(f"  - {subscriber3.name} підписався на 'Kyiv Post' та 'Vogue'")
    
    print_separator("ДЕНЬ 2: ВИПУСК ТА РОЗПОДІЛ ВИДАНЬ")
    
    publisher = Publisher("Видавництво 'Україна'", factory)
    
    print(f"Видавець '{publisher.name}' готує випуск нових видань...")
    
    publication1 = publisher.publish("newspaper", "Kyiv Post", 123)
    publication2 = publisher.publish("magazine", "Vogue", 5)
    
    print(f"\nВидано видання:")
    print(f"  - {publication1}")
    print(f"  - {publication2}")
    
    print(f"\nВидавець відправляє видання до поштового відділення...")
    post_office.receive_publication(publication1)
    post_office.receive_publication(publication2)
    
    print_separator("РЕЗУЛЬТАТИ ДОСТАВКИ")
    
    print(f"\n{subscriber1.name} отримав:")
    for pub in subscriber1.received_publications:
        print(f"  - {pub}")
    
    print(f"\n{subscriber2.name} отримала:")
    for pub in subscriber2.received_publications:
        print(f"  - {pub}")
    
    print(f"\n{subscriber3.name} отримав:")
    for pub in subscriber3.received_publications:
        print(f"  - {pub}")
    
    print_separator("СТАН СИСТЕМИ")
    
    print(f"Поштове відділення обробляє видання автоматично через Observer")
    print(f"Передплатники отримують видання через обрану стратегію доставки")
    print(f"Всі принципи SOLID дотримано: розділення відповідальності, відкритості/закритості, інверсії залежностей")


if __name__ == '__main__':
    main()
