class NotificationChannel:
    def __init__(self, recipient: str) -> None:
        self.recipient = recipient

    def send(self, message: str) -> str:
        return f"Sending to {self.recipient}: {message}"


class EncryptedEmailChannel(NotificationChannel):
    def __init__(self, recipient: str, encryption_key: str) -> None:
        super().__init__(recipient)
        self.encryption_key = encryption_key

    def send(self, message: str) -> str:
        encrypted_message = super().send(message)
        return f"[ENCRYPTED: {self.encryption_key}] {encrypted_message}"


class MockChannel:
    def __init__(self) -> None:
        self.sent_messages: list[str] = []

    def send(self, message: str) -> str:
        self.sent_messages.append(message)
        return "MOCK_SENT"


def notify_all(channels: list, message: str) -> list[str]:
    return [channel.send(message) for channel in channels]


if __name__ == "__main__":
    channels = [
        NotificationChannel("alice@example.com"),
        EncryptedEmailChannel("bob@example.com", "AES-256"),
        MockChannel(),
    ]
    results = notify_all(channels, "Server reboot at 02:00 UTC")
    print(results)
