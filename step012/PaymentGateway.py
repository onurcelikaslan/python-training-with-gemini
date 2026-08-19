from typing import Protocol


class PaymentGateway(Protocol):
    def charge(self, amount_in_cents: int, currency: str) -> dict[str, str | int | bool]: ...


class StripeGateway:
    def __init__(self, api_key:str): 
        self.api_key = api_key
        
    def charge(self, amount_in_cents: int, currency: str) -> dict[str, str | int | bool]: 
        return {"provider": "stripe", "amount": amount_in_cents, "currency": currency, "success": True}
        

class PayPalGateway:
    def __init__(self, client_id: str, client_secret: str): 
        self.client_id = client_id
        self.client_secret = client_secret

    def charge(self, amount_in_cents: int, currency: str) -> dict[str, str | int | bool]: 
        return {"provider": "paypal", "amount": amount_in_cents, "currency": currency, "success": True}


def process_order(gateway: PaymentGateway, amount: int, currency: str = "USD") -> None:
    res = gateway.charge(amount, currency) 
    print(f"[Payment Success] provider={res['provider']} amount={res['amount']} {res['currency']}")

process_order(StripeGateway("key-001"), 100, "USD")
process_order(PayPalGateway("id-123", "secret"), 200, "USD")