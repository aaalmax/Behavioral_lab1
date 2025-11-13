# Система "Поштове відділення" - Документація

## Опис проекту

Система "Поштове відділення" - це програмна реалізація системи підписки на видання з використанням об'єктно-орієнтованого підходу та шаблонів проектування. Система демонструє роботу трьох ключових шаблонів: **Observer**, **Factory Method** та **Strategy**.

## Архітектура системи

### Основні компоненти

Система складається з наступних основних компонентів:

1. **PostOffice** (Поштове відділення) - центральний компонент, який управляє підписками та сповіщає передплатників
2. **Publisher** (Видавець) - створює та публікує нові видання
3. **Subscriber** (Передплатник) - отримує та зберігає видання
4. **Publication** (Видання) - абстрактний клас для газет та журналів
5. **PublicationFactory** (Фабрика видань) - створює об'єкти видань
6. **IDeliveryStrategy** (Стратегія доставки) - інтерфейс для різних способів доставки

### Використані шаблони проектування

#### 1. Observer Pattern (Спостерігач)

**Реалізація**: `PostOffice` (Subject) сповіщає `Subscriber` (Observer) про нові надходження видання.

**Як працює**:
- Передплатники підписуються на конкретні видання через метод `post_office.subscribe()`
- Коли видавець відправляє нове видання до поштового відділення через `post_office.receive_publication()`, всі підписані передплатники автоматично отримують сповіщення
- Метод `subscriber.update()` викликається для кожного передплатника, який підписаний на це видання

**Переваги**:
- Низьке зчеплення між компонентами
- Динамічна підписка/відписка
- Легке масштабування

#### 2. Factory Method Pattern (Фабричний метод)

**Реалізація**: `PublicationFactory` створює об'єкти `Publication` без необхідності знати конкретні класи.

**Як працює**:
- Видавець використовує фабрику для створення видань: `factory.create_publication("newspaper", "Kyiv Post", 123)`
- Фабрика визначає тип видання (newspaper/magazine) та створює відповідний об'єкт
- Видавець не знає про конкретні класи `Newspaper` та `Magazine`

**Переваги**:
- Інкапсуляція логіки створення
- Легке додавання нових типів видань
- Зменшення зчеплення між компонентами

#### 3. Strategy Pattern (Стратегія)

**Реалізація**: `IDeliveryStrategy` та його реалізації (`StandardMailDeliveryStrategy`, `ExpressMailDeliveryStrategy`, `DigitalDeliveryStrategy`) інкапсулюють різні алгоритми доставки.

**Як працює**:
- Кожен передплатник має свою стратегію доставки, яка передається в конструктор
- Коли передплатник отримує видання через `update()`, автоматично викликається метод `delivery_strategy.deliver()`
- Різні передплатники можуть мати різні стратегії доставки

**Переваги**:
- Легке додавання нових стратегій доставки
- Вибір стратегії на рівні передплатника
- Незалежне тестування стратегій

## Структура файлів

```
Behavioral_lab1/
├── main.py              # Головна програма, демонстрація роботи системи
├── interactive.py       # Інтерактивна версія з введенням даних з консолі
├── post_office.py       # Клас PostOffice (Observer Pattern - Subject)
├── subscriber.py        # Клас Subscriber (Observer Pattern - Observer)
├── publisher.py         # Клас Publisher
├── publication.py       # Абстрактний клас Publication та його нащадки
├── factory.py           # Клас PublicationFactory (Factory Method Pattern)
├── strategy.py          # Інтерфейс IDeliveryStrategy та реалізації (Strategy Pattern)
└── README.md            # Ця документація
```

## Детальний опис компонентів

### 1. publication.py

**Призначення**: Визначає структуру видань та їх типи.

**Класи**:
- `Publication` (абстрактний клас)
  - `title` (str): Назва видання
  - `issue_number` (int): Номер випуску
  - Методи: `__str__()`, `__repr__()`

- `Newspaper(Publication)`: Конкретна реалізація для газет
- `Magazine(Publication)`: Конкретна реалізація для журналів

**Відповідальність**: Представляє дані видання.

### 2. factory.py

**Призначення**: Створює об'єкти видань за типом.

**Клас**: `PublicationFactory`

**Методи**:
- `create_publication(pub_type: str, title: str, issue_number: int) -> Optional[Publication]`
  - Створює об'єкт `Newspaper` або `Magazine` залежно від `pub_type`
  - Повертає `None`, якщо тип невідомий

**Відповідальність**: Інкапсуляція логіки створення об'єктів Publication.

### 3. publisher.py

**Призначення**: Випускає нові видання.

**Клас**: `Publisher`

**Властивості**:
- `name` (str): Назва видавництва

**Методи**:
- `publish(pub_type: str, title: str, issue_number: int) -> Publication`
  - Використовує фабрику для створення видання
  - Викидає `ValueError`, якщо тип видання невідомий

**Відповідальність**: Випуск нових видань через фабрику.

### 4. strategy.py

**Призначення**: Визначає стратегії доставки видань.

**Класи**:
- `IDeliveryStrategy` (абстрактний клас/інтерфейс)
  - Метод: `deliver(publication: Publication, subscriber: Subscriber) -> None`

**Реалізації**:
- `StandardMailDeliveryStrategy`: Стандартна поштова доставка
- `ExpressMailDeliveryStrategy`: Експрес-доставка
- `DigitalDeliveryStrategy`: Цифрова доставка

**Відповідальність**: Інкапсуляція алгоритмів доставки.

### 5. subscriber.py

**Призначення**: Представляє передплатника, який отримує видання.

**Клас**: `Subscriber`

**Властивості**:
- `name` (str): Ім'я передплатника
- `delivery_strategy` (IDeliveryStrategy): Стратегія доставки
- `received_publications` (List[Publication]): Список отриманих видань

**Методи**:
- `update(publication: Publication) -> None`
  - Додає видання до списку отриманих
  - Викликає стратегію доставки

**Відповідальність**: Отримання та зберігання видань, використання стратегії доставки.

### 6. post_office.py

**Призначення**: Управляє підписками та сповіщає передплатників про нові видання.

**Клас**: `PostOffice`

**Властивості**:
- `_subscriptions` (Dict[str, List[Subscriber]]): Словник підписок (назва видання -> список передплатників)

**Методи**:
- `subscribe(subscriber: Subscriber, publication_title: str) -> None`
  - Додає передплатника до списку підписок на видання
  - Автоматично створює запис, якщо видання не існує

- `unsubscribe(subscriber: Subscriber, publication_title: str) -> None`
  - Видаляє передплатника зі списку підписок

- `receive_publication(publication: Publication) -> None`
  - Отримує нове видання від видавця
  - Сповіщає всіх підписаних передплатників через `subscriber.update()`

- `get_subscribers_for(publication_title: str) -> List[Subscriber]`
  - Повертає список всіх передплатників для конкретного видання

**Відповідальність**: Управління підписками та сповіщення передплатників (Observer Pattern - Subject).

### 7. main.py

**Призначення**: Демонстрація роботи системи.

**Функції**:
- `print_separator(title: str)`: Допоміжна функція для форматування виводу
- `main()`: Головна функція, яка:
  1. Створює компоненти системи
  2. Реєструє передплатників
  3. Випускає видання
  4. Показує результати доставки

### 8. interactive.py

**Призначення**: Інтерактивна версія програми з можливістю введення даних з консолі.

**Функції**:
- `main()`: Головна функція з інтерактивним меню
- `create_subscriber()`: Створення нового передплатника з введенням імені та вибором стратегії
- `subscribe_to_publication()`: Підписка передплатника на видання
- `unsubscribe_from_publication()`: Відписка передплатника від видання
- `publish_publication()`: Створення та публікація нового видання
- `view_all_subscribers()`: Перегляд всіх передплатників
- `view_subscriber_subscriptions()`: Перегляд підписок конкретного передплатника
- `view_subscriber_received()`: Перегляд отриманих видань передплатника
- `view_all_subscriptions()`: Перегляд всіх підписок по виданнях
- `run_demo()`: Запуск демонстраційного прикладу з `main.py`

**Меню програми**:
1. Створити передплатника
2. Підписати передплатника на видання
3. Відписати передплатника від видання
4. Створити та опублікувати видання
5. Переглянути всіх передплатників
6. Переглянути підписки передплатника
7. Переглянути отримані видання передплатника
8. Переглянути всі підписки по виданнях
9. Демонстрація роботи (автоматичний приклад)
0. Вийти з програми

## Як запустити програму

### Вимоги

- Python 3.7 або новіша версія

### Інструкції з запуску

#### Варіант 1: Демонстраційна версія (main.py)

1. **Переконайтеся, що ви знаходитесь в директорії проекту**:
   ```bash
   cd C:\Pythonproj\Behavioral_lab1
   ```

2. **Запустіть програму**:
   ```bash
   python main.py
   ```

   Або:
   ```bash
   python3 main.py
   ```

3. **Очікуваний вивід**:
   Програма виведе інформацію про:
   - Налаштування системи
   - Реєстрацію передплатників
   - Випуск видань
   - Результати доставки
   - Загальний стан системи

#### Варіант 2: Інтерактивна версія (interactive.py) - **РЕКОМЕНДОВАНО**

1. **Переконайтеся, що ви знаходитесь в директорії проекту**:
   ```bash
   cd C:\Pythonproj\Behavioral_lab1
   ```

2. **Запустіть інтерактивну версію**:
   ```bash
   python interactive.py
   ```

   Або:
   ```bash
   python3 interactive.py
   ```

3. **Використання інтерактивного меню**:
   - Після запуску відобразиться головне меню з опціями
   - Введіть номер опції (0-9) та натисніть Enter
   - Слідуйте інструкціям на екрані для введення даних
   - Використовуйте опцію 0 для виходу з програми

**Приклад роботи з інтерактивною версією**:
1. Створіть передплатників (опція 1) - введіть ім'я та виберіть стратегію доставки
2. Підпишіть їх на видання (опція 2) - виберіть передплатника та введіть назву видання
3. Створіть та опублікуйте видання (опція 4) - виберіть тип, введіть назву та номер випуску
4. Перегляньте результати (опція 7) - подивіться, які видання отримав передплатник

### Приклад виводу

```
============================================================
 НАЛАШТУВАННЯ СИСТЕМИ
============================================================
Створено поштове відділення
Створено передплатників:
  - Іван Петренко (стандартна доставка)
  - Марія Коваленко (цифрова доставка)
  - Олександр Сидоренко (експрес-доставка)

============================================================
 ДЕНЬ 1: РЕЄСТРАЦІЯ ПЕРЕДПЛАТНИКІВ
============================================================
Підписки оформлено:
  - Іван Петренко підписався на 'Kyiv Post'
  - Марія Коваленко підписалася на 'Vogue'
  - Олександр Сидоренко підписався на 'Kyiv Post' та 'Vogue'

============================================================
 ДЕНЬ 2: ВИПУСК ТА РОЗПОДІЛ ВИДАНЬ
============================================================
Видавець 'Видавництво 'Україна'' готує випуск нових видань...

Видано видання:
  - Kyiv Post #123
  - Vogue #5

Видавець відправляє видання до поштового відділення...

============================================================
 РЕЗУЛЬТАТИ ДОСТАВКИ
============================================================

Іван Петренко отримав:
  - Kyiv Post #123

Марія Коваленко отримала:
  - Vogue #5

Олександр Сидоренко отримав:
  - Kyiv Post #123
  - Vogue #5
```

## Як тестувати програму

### Ручне тестування

#### Тест 1: Базова функціональність

1. Запустіть програму
2. Перевірте, що:
   - Створюються всі компоненти
   - Передплатники реєструються
   - Видання створюються та розподіляються
   - Передплатники отримують тільки ті видання, на які підписані

#### Тест 2: Підписка/відписка

Додайте в `main.py` після реєстрації:

```python
# Тест відписки
print("\nТест відписки:")
post_office.unsubscribe(subscriber1, "Kyiv Post")
print(f"{subscriber1.name} відписався від 'Kyiv Post'")

# Випускаємо нове видання
publication3 = publisher.publish("newspaper", "Kyiv Post", 124)
post_office.receive_publication(publication3)

# Перевіряємо, що subscriber1 не отримав видання
print(f"\n{subscriber1.name} отримав: {len(subscriber1.received_publications)} видання")
```

#### Тест 3: Різні стратегії доставки

Створіть тестовий файл `test_delivery.py`:

```python
from subscriber import Subscriber
from strategy import StandardMailDeliveryStrategy, ExpressMailDeliveryStrategy, DigitalDeliveryStrategy
from publication import Newspaper

def test_delivery_strategies():
    # Створюємо передплатників з різними стратегіями
    standard_sub = Subscriber("Тест 1", StandardMailDeliveryStrategy())
    express_sub = Subscriber("Тест 2", ExpressMailDeliveryStrategy())
    digital_sub = Subscriber("Тест 3", DigitalDeliveryStrategy())
    
    # Створюємо тестове видання
    test_publication = Newspaper("Test News", 1)
    
    # Симулюємо доставку
    standard_sub.update(test_publication)
    express_sub.update(test_publication)
    digital_sub.update(test_publication)
    
    # Перевіряємо результат
    assert len(standard_sub.received_publications) == 1
    assert len(express_sub.received_publications) == 1
    assert len(digital_sub.received_publications) == 1
    assert standard_sub.received_publications[0] == test_publication
    
    print("✓ Всі тести стратегій доставки пройдено")

if __name__ == "__main__":
    test_delivery_strategies()
```

#### Тест 4: Фабрика видань

Створіть тестовий файл `test_factory.py`:

```python
from factory import PublicationFactory
from publication import Newspaper, Magazine

def test_factory():
    factory = PublicationFactory()
    
    # Тест створення газети
    newspaper = factory.create_publication("newspaper", "Test News", 1)
    assert isinstance(newspaper, Newspaper)
    assert newspaper.title == "Test News"
    assert newspaper.issue_number == 1
    
    # Тест створення журналу
    magazine = factory.create_publication("magazine", "Test Mag", 1)
    assert isinstance(magazine, Magazine)
    assert magazine.title == "Test Mag"
    
    # Тест невідомого типу
    unknown = factory.create_publication("book", "Test Book", 1)
    assert unknown is None
    
    print("✓ Всі тести фабрики пройдено")

if __name__ == "__main__":
    test_factory()
```

#### Тест 5: Observer Pattern

Створіть тестовий файл `test_observer.py`:

```python
from post_office import PostOffice
from subscriber import Subscriber
from publication import Newspaper, Magazine
from strategy import StandardMailDeliveryStrategy

def test_observer():
    post_office = PostOffice()
    strategy = StandardMailDeliveryStrategy()
    
    sub1 = Subscriber("Тест 1", strategy)
    sub2 = Subscriber("Тест 2", strategy)
    
    # Підписуємося
    post_office.subscribe(sub1, "Test News")
    post_office.subscribe(sub2, "Test News")
    
    # Перевіряємо кількість підписників
    subscribers = post_office.get_subscribers_for("Test News")
    assert len(subscribers) == 2
    
    # Створюємо та надсилаємо видання
    publication = Newspaper("Test News", 1)
    post_office.receive_publication(publication)
    
    # Перевіряємо, що обидва отримали видання
    assert len(sub1.received_publications) == 1
    assert len(sub2.received_publications) == 1
    assert sub1.received_publications[0] == publication
    assert sub2.received_publications[0] == publication
    
    # Тест відписки
    post_office.unsubscribe(sub1, "Test News")
    subscribers = post_office.get_subscribers_for("Test News")
    assert len(subscribers) == 1
    
    print("✓ Всі тести Observer Pattern пройдено")

if __name__ == "__main__":
    test_observer()
```

### Автоматичне тестування (unittest)

Створіть файл `test_all.py` для комплексного тестування:

```python
import unittest
from post_office import PostOffice
from subscriber import Subscriber
from publisher import Publisher
from factory import PublicationFactory
from publication import Newspaper, Magazine
from strategy import StandardMailDeliveryStrategy, ExpressMailDeliveryStrategy, DigitalDeliveryStrategy

class TestPostOfficeSystem(unittest.TestCase):
    
    def setUp(self):
        """Налаштування перед кожним тестом"""
        self.factory = PublicationFactory()
        self.post_office = PostOffice()
        self.publisher = Publisher("Test Publisher", self.factory)
        self.strategy = StandardMailDeliveryStrategy()
    
    def test_publication_creation(self):
        """Тест створення видань"""
        newspaper = self.factory.create_publication("newspaper", "Test News", 1)
        self.assertIsInstance(newspaper, Newspaper)
        
        magazine = self.factory.create_publication("magazine", "Test Mag", 1)
        self.assertIsInstance(magazine, Magazine)
    
    def test_subscription(self):
        """Тест підписки"""
        subscriber = Subscriber("Test User", self.strategy)
        self.post_office.subscribe(subscriber, "Test News")
        
        subscribers = self.post_office.get_subscribers_for("Test News")
        self.assertIn(subscriber, subscribers)
    
    def test_notification(self):
        """Тест сповіщення передплатників"""
        subscriber = Subscriber("Test User", self.strategy)
        self.post_office.subscribe(subscriber, "Test News")
        
        publication = self.publisher.publish("newspaper", "Test News", 1)
        self.post_office.receive_publication(publication)
        
        self.assertEqual(len(subscriber.received_publications), 1)
        self.assertEqual(subscriber.received_publications[0], publication)
    
    def test_unsubscribe(self):
        """Тест відписки"""
        subscriber = Subscriber("Test User", self.strategy)
        self.post_office.subscribe(subscriber, "Test News")
        self.post_office.unsubscribe(subscriber, "Test News")
        
        subscribers = self.post_office.get_subscribers_for("Test News")
        self.assertNotIn(subscriber, subscribers)
    
    def test_multiple_subscribers(self):
        """Тест кількох передплатників"""
        sub1 = Subscriber("User 1", self.strategy)
        sub2 = Subscriber("User 2", self.strategy)
        
        self.post_office.subscribe(sub1, "Test News")
        self.post_office.subscribe(sub2, "Test News")
        
        publication = self.publisher.publish("newspaper", "Test News", 1)
        self.post_office.receive_publication(publication)
        
        self.assertEqual(len(sub1.received_publications), 1)
        self.assertEqual(len(sub2.received_publications), 1)
    
    def test_delivery_strategies(self):
        """Тест різних стратегій доставки"""
        standard_strategy = StandardMailDeliveryStrategy()
        express_strategy = ExpressMailDeliveryStrategy()
        digital_strategy = DigitalDeliveryStrategy()
        
        sub1 = Subscriber("User 1", standard_strategy)
        sub2 = Subscriber("User 2", express_strategy)
        sub3 = Subscriber("User 3", digital_strategy)
        
        publication = Newspaper("Test News", 1)
        
        sub1.update(publication)
        sub2.update(publication)
        sub3.update(publication)
        
        self.assertEqual(len(sub1.received_publications), 1)
        self.assertEqual(len(sub2.received_publications), 1)
        self.assertEqual(len(sub3.received_publications), 1)

if __name__ == '__main__':
    unittest.main()
```

**Запуск тестів**:
```bash
python test_all.py
```

Або з детальним виводом:
```bash
python -m unittest test_all -v
```

## Розширення системи

### Додавання нового типу видання

1. Створіть новий клас у `publication.py`:
```python
class Book(Publication):
    def __init__(self, title: str, issue_number: int):
        super().__init__(title, issue_number)
```

2. Додайте обробку в `factory.py`:
```python
elif pub_type.lower() == "book":
    return Book(title, issue_number)
```

3. Використовуйте в `main.py`:
```python
publication = publisher.publish("book", "Test Book", 1)
```

### Додавання нової стратегії доставки

1. Створіть новий клас у `strategy.py`:
```python
class DroneDeliveryStrategy(IDeliveryStrategy):
    def deliver(self, publication: 'Publication', subscriber: 'Subscriber') -> None:
        pass
```

2. Використовуйте в `main.py`:
```python
drone_strategy = DroneDeliveryStrategy()
subscriber = Subscriber("Test User", drone_strategy)
```

**Важливо**: Жодні інші класи не потребують змін!

## Принципи SOLID

Система дотримується всіх принципів SOLID:

1. **SRP (Single Responsibility Principle)**: Кожен клас має одну відповідальність
2. **OCP (Open/Closed Principle)**: Система відкрита для розширення, закрита для модифікації
3. **LSP (Liskov Substitution Principle)**: Підкласи можуть замінювати базові класи
4. **ISP (Interface Segregation Principle)**: Інтерфейси містять лише необхідні методи
5. **DIP (Dependency Inversion Principle)**: Залежності спрямовані на абстракції, а не на конкретні класи

## Висновок

Система "Поштове відділення" демонструє ефективне використання об'єктно-орієнтованого програмування та шаблонів проектування для створення гнучкої, масштабованої та підтримуваної системи. Архітектура дозволяє легко розширювати функціональність без зміни існуючого коду.

## Питання та підтримка

Для питань або проблем з програмою, перевірте:
1. Правильність встановлення Python
2. Наявність всіх файлів у проекті
3. Коректність синтаксису в зміненому коді

---

**Версія документації**: 1.0  
**Дата створення**: 2025

