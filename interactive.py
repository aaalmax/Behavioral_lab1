from post_office import PostOffice
from subscriber import Subscriber
from publisher import Publisher
from factory import PublicationFactory
from strategy import StandardMailDeliveryStrategy, ExpressMailDeliveryStrategy, DigitalDeliveryStrategy


def print_separator(title: str = ""):
    """Друкує роздільник з заголовком"""
    if title:
        print("\n" + "=" * 60)
        print(f" {title}")
        print("=" * 60)
    else:
        print("\n" + "-" * 60)


def print_menu():
    """Виводить головне меню"""
    print_separator("ГОЛОВНЕ МЕНЮ")
    print("1. Створити передплатника")
    print("2. Підписати передплатника на видання")
    print("3. Відписати передплатника від видання")
    print("4. Створити та опублікувати видання")
    print("5. Переглянути всіх передплатників")
    print("6. Переглянути підписки передплатника")
    print("7. Переглянути отримані видання передплатника")
    print("8. Переглянути всі підписки по виданнях")
    print("9. Демонстрація роботи (автоматичний приклад)")
    print("0. Вийти з програми")
    print_separator()


def get_strategy_choice():
    """Отримує вибір стратегії доставки від користувача"""
    print("\nВиберіть стратегію доставки:")
    print("1. Стандартна поштова доставка")
    print("2. Експрес-доставка")
    print("3. Цифрова доставка")
    
    while True:
        choice = input("Ваш вибір (1-3): ").strip()
        if choice == "1":
            return StandardMailDeliveryStrategy()
        elif choice == "2":
            return ExpressMailDeliveryStrategy()
        elif choice == "3":
            return DigitalDeliveryStrategy()
        else:
            print("Будь ласка, введіть 1, 2 або 3")


def create_subscriber(subscribers: list, post_office: PostOffice, factory: PublicationFactory):
    """Створює нового передплатника"""
    print_separator("СТВОРЕННЯ ПЕРЕДПЛАТНИКА")
    
    name = input("Введіть ім'я передплатника: ").strip()
    if not name:
        print("Помилка: ім'я не може бути порожнім")
        return
    
    # Перевірка на дублікати
    if any(sub.name == name for sub in subscribers):
        print(f"Помилка: передплатник з ім'ям '{name}' вже існує")
        return
    
    strategy = get_strategy_choice()
    subscriber = Subscriber(name, strategy)
    subscribers.append(subscriber)
    
    strategy_name = {
        StandardMailDeliveryStrategy: "стандартна доставка",
        ExpressMailDeliveryStrategy: "експрес-доставка",
        DigitalDeliveryStrategy: "цифрова доставка"
    }.get(type(strategy), "невідома")
    
    print(f"\n✓ Передплатник '{name}' створено зі стратегією: {strategy_name}")


def subscribe_to_publication(subscribers: list, post_office: PostOffice):
    """Підписує передплатника на видання"""
    print_separator("ПІДПИСКА НА ВИДАННЯ")
    
    if not subscribers:
        print("Помилка: спочатку створіть хоча б одного передплатника")
        return
    
    print("\nДоступні передплатники:")
    for i, sub in enumerate(subscribers, 1):
        print(f"{i}. {sub.name}")
    
    try:
        choice = int(input("\nВиберіть номер передплатника: ").strip())
        if choice < 1 or choice > len(subscribers):
            print("Помилка: невірний номер передплатника")
            return
        subscriber = subscribers[choice - 1]
    except ValueError:
        print("Помилка: введіть число")
        return
    
    publication_title = input("Введіть назву видання для підписки: ").strip()
    if not publication_title:
        print("Помилка: назва видання не може бути порожньою")
        return
    
    post_office.subscribe(subscriber, publication_title)
    print(f"\n✓ {subscriber.name} підписався на '{publication_title}'")


def unsubscribe_from_publication(subscribers: list, post_office: PostOffice):
    """Відписує передплатника від видання"""
    print_separator("ВІДПИСКА ВІД ВИДАННЯ")
    
    if not subscribers:
        print("Помилка: немає передплатників")
        return
    
    print("\nДоступні передплатники:")
    for i, sub in enumerate(subscribers, 1):
        print(f"{i}. {sub.name}")
    
    try:
        choice = int(input("\nВиберіть номер передплатника: ").strip())
        if choice < 1 or choice > len(subscribers):
            print("Помилка: невірний номер передплатника")
            return
        subscriber = subscribers[choice - 1]
    except ValueError:
        print("Помилка: введіть число")
        return
    
    publication_title = input("Введіть назву видання для відписки: ").strip()
    if not publication_title:
        print("Помилка: назва видання не може бути порожньою")
        return
    
    post_office.unsubscribe(subscriber, publication_title)
    print(f"\n✓ {subscriber.name} відписався від '{publication_title}'")


def publish_publication(publisher: Publisher, post_office: PostOffice):
    """Створює та публікує нове видання"""
    print_separator("ПУБЛІКАЦІЯ ВИДАННЯ")
    
    print("\nВиберіть тип видання:")
    print("1. Газета (newspaper)")
    print("2. Журнал (magazine)")
    
    pub_type_choice = input("Ваш вибір (1-2): ").strip()
    if pub_type_choice == "1":
        pub_type = "newspaper"
    elif pub_type_choice == "2":
        pub_type = "magazine"
    else:
        print("Помилка: невірний вибір")
        return
    
    title = input("Введіть назву видання: ").strip()
    if not title:
        print("Помилка: назва не може бути порожньою")
        return
    
    try:
        issue_number = int(input("Введіть номер випуску: ").strip())
    except ValueError:
        print("Помилка: номер випуску має бути числом")
        return
    
    try:
        publication = publisher.publish(pub_type, title, issue_number)
        print(f"\n✓ Видання створено: {publication}")
        
        post_office.receive_publication(publication)
        print(f"✓ Видання відправлено до поштового відділення та розподілено передплатникам")
    except ValueError as e:
        print(f"Помилка: {e}")


def view_all_subscribers(subscribers: list):
    """Виводить список всіх передплатників"""
    print_separator("ВСІ ПЕРЕДПЛАТНИКИ")
    
    if not subscribers:
        print("Передплатників немає")
        return
    
    for i, sub in enumerate(subscribers, 1):
        strategy_name = {
            StandardMailDeliveryStrategy: "стандартна",
            ExpressMailDeliveryStrategy: "експрес",
            DigitalDeliveryStrategy: "цифрова"
        }.get(type(sub.delivery_strategy), "невідома")
        
        print(f"{i}. {sub.name} (стратегія доставки: {strategy_name})")
        print(f"   Отримано видання: {len(sub.received_publications)}")


def view_subscriber_subscriptions(subscribers: list, post_office: PostOffice):
    """Виводить підписки конкретного передплатника"""
    print_separator("ПІДПИСКИ ПЕРЕДПЛАТНИКА")
    
    if not subscribers:
        print("Помилка: немає передплатників")
        return
    
    print("\nДоступні передплатники:")
    for i, sub in enumerate(subscribers, 1):
        print(f"{i}. {sub.name}")
    
    try:
        choice = int(input("\nВиберіть номер передплатника: ").strip())
        if choice < 1 or choice > len(subscribers):
            print("Помилка: невірний номер передплатника")
            return
        subscriber = subscribers[choice - 1]
    except ValueError:
        print("Помилка: введіть число")
        return
    
    # Знаходимо всі видання, на які підписаний передплатник
    all_publications = set()
    for pub_title, subs_list in post_office._subscriptions.items():
        if subscriber in subs_list:
            all_publications.add(pub_title)
    
    if all_publications:
        print(f"\n{subscriber.name} підписаний на:")
        for pub in sorted(all_publications):
            print(f"  - {pub}")
    else:
        print(f"\n{subscriber.name} не підписаний на жодне видання")


def view_subscriber_received(subscribers: list):
    """Виводить отримані видання передплатника"""
    print_separator("ОТРИМАНІ ВИДАННЯ ПЕРЕДПЛАТНИКА")
    
    if not subscribers:
        print("Помилка: немає передплатників")
        return
    
    print("\nДоступні передплатники:")
    for i, sub in enumerate(subscribers, 1):
        print(f"{i}. {sub.name}")
    
    try:
        choice = int(input("\nВиберіть номер передплатника: ").strip())
        if choice < 1 or choice > len(subscribers):
            print("Помилка: невірний номер передплатника")
            return
        subscriber = subscribers[choice - 1]
    except ValueError:
        print("Помилка: введіть число")
        return
    
    if subscriber.received_publications:
        print(f"\n{subscriber.name} отримав {len(subscriber.received_publications)} видання:")
        for pub in subscriber.received_publications:
            print(f"  - {pub}")
    else:
        print(f"\n{subscriber.name} ще не отримав жодного видання")


def view_all_subscriptions(post_office: PostOffice):
    """Виводить всі підписки по виданнях"""
    print_separator("ВСІ ПІДПИСКИ ПО ВИДАННЯХ")
    
    if not post_office._subscriptions:
        print("Підписок немає")
        return
    
    for pub_title, subs_list in sorted(post_office._subscriptions.items()):
        if subs_list:  # Якщо є передплатники
            print(f"\n{pub_title}:")
            for sub in subs_list:
                print(f"  - {sub.name}")
        else:
            print(f"\n{pub_title}: (немає передплатників)")


def run_demo():
    """Запускає демонстраційний приклад"""
    print_separator("ДЕМОНСТРАЦІЯ РОБОТИ СИСТЕМИ")
    print("Запускається автоматичний приклад...")
    
    from main import main as demo_main
    demo_main()


def main():
    """Головна функція інтерактивної програми"""
    print_separator("СИСТЕМА 'ПОШТОВЕ ВІДДІЛЕННЯ'")
    print("Ласкаво просимо до інтерактивної версії програми!")
    
    # Ініціалізація системи
    factory = PublicationFactory()
    post_office = PostOffice()
    publisher = Publisher("Видавництво 'Україна'", factory)
    subscribers = []
    
    print("\n✓ Система ініціалізована")
    print(f"✓ Видавець: {publisher.name}")
    
    while True:
        print_menu()
        choice = input("Виберіть опцію: ").strip()
        
        if choice == "0":
            print_separator("ДЯКУЄМО ЗА ВИКОРИСТАННЯ!")
            break
        elif choice == "1":
            create_subscriber(subscribers, post_office, factory)
        elif choice == "2":
            subscribe_to_publication(subscribers, post_office)
        elif choice == "3":
            unsubscribe_from_publication(subscribers, post_office)
        elif choice == "4":
            publish_publication(publisher, post_office)
        elif choice == "5":
            view_all_subscribers(subscribers)
        elif choice == "6":
            view_subscriber_subscriptions(subscribers, post_office)
        elif choice == "7":
            view_subscriber_received(subscribers)
        elif choice == "8":
            view_all_subscriptions(post_office)
        elif choice == "9":
            run_demo()
        else:
            print("\nПомилка: невірний вибір. Будь ласка, виберіть опцію від 0 до 9")
        
        input("\nНатисніть Enter для продовження...")


if __name__ == '__main__':
    main()

