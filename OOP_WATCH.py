from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Type


# 1. СЛОЙ ДАННЫХ (Абстракция данных)
@dataclass(frozen=True)
class Event:
    """Неизменяемый (immutable) объект события, содержащий данные для рассылки."""
    title: str
    message: str
    level: str = "INFO"


# 2. ИНТЕРФЕЙСЫ (Абстрактные классы-контракты)
class NotificationSender(ABC):
    """Абстрактный класс (интерфейс) для всех каналов отправки."""
    
    @abstractmethod
    def send(self, event: Event) -> None:
        """Каждый подписчик обязан реализовать этот метод."""
        pass


# 3. КОНКРЕТНЫЕ РЕАЛИЗАЦИИ (Полиморфизм и Инкапсуляция)
class EmailNotificationSender(NotificationSender):
    def __init__(self, admin_email: str):
        self._admin_email = admin_email  # Инкапсулированное свойство

    def send(self, event: Event) -> None:
        # Здесь могла бы быть реальная логика работы с SMTP / API
        print(f"[Email via {self._admin_email}] Отправлено: {event.title} -> {event.message}")


class TelegramNotificationSender(NotificationSender):
    def __init__(self, chat_id: str):
        self._chat_id = chat_id

    def send(self, event: Event) -> None:
        # Здесь могла бы быть логика работы с HTTP-запросами к Telegram API
        print(f"[Telegram Chat {self._chat_id}] Отправлено [{event.level}]: {event.message}")


# 4. ПАТТЕРН "ФАБРИКА" (Управление жизненным циклом объектов)
class NotificationFactory:
    """Фабрика для динамической регистрации и создания сендеров."""
    _registry: Dict[str, Type[NotificationSender]] = {}

    @classmethod
    def register_sender(cls, sender_type: str, sender_class: Type[NotificationSender]) -> None:
        """Позволяет расширять систему новыми сендерами без изменения кода фабрики."""
        cls._registry[sender_type] = sender_class

    @classmethod
    def create_sender(cls, sender_type: str, **kwargs) -> NotificationSender:
        """Фабричный метод для создания объекта."""
        sender_class = cls._registry.get(sender_type)
        if not sender_class:
            raise ValueError(f"Тип уведомления '{sender_type}' не поддерживается.")
        return sender_class(**kwargs)


# 5. ПАТТЕРН "НАБЛЮДАТЕЛЬ" (Менеджер событий / Слабая связанность)
class EventManager:
    """Управляет подписками и рассылает уведомления (Publisher)."""
    
    def __init__(self) -> None:
        self._listeners: List[NotificationSender] = []

    def subscribe(self, listener: NotificationSender) -> None:
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener: NotificationSender) -> None:
        if listener in self._listeners:
            self._listeners.remove(listener)

    def notify(self, event: Event) -> None:
        """Уведомляет всех подписчиков. Сам менеджер не знает, КУДА уходят данные."""
        for listener in self._listeners:
            listener.send(event)


# =====================================================================
# ДЕМОНСТРАЦИЯ РАБОТЫ (Клиентский код)
# =====================================================================
if __name__ == "__main__":
    # Шаг 1: Регистрируем типы уведомлений в фабрике
    NotificationFactory.register_sender("email", EmailNotificationSender)
    NotificationFactory.register_sender("telegram", TelegramNotificationSender)

    # Шаг 2: Создаем объекты через фабрику (клиент не знает о конкретных классах)
    email_channel = NotificationFactory.create_sender("email", admin_email="admin@company.com")
    tg_channel = NotificationFactory.create_sender("telegram", chat_id="@prod_alerts")

    # Шаг 3: Инициализируем менеджер событий и подписываем каналы
    notifier = EventManager()
    notifier.subscribe(email_channel)
    notifier.subscribe(tg_channel)

    # Шаг 4: Создаем событие (например, падение сервера или успешная оплата)
    server_crash = Event(
        title="Ошибка системы!",
        message="Сервер Базы Данных не отвечает.",
        level="CRITICAL"
    )

    # Шаг 5: Публикуем событие
    print("--- Запуск уведомления о критическом событии ---")
    notifier.notify(server_crash)
