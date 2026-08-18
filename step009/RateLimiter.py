class RateLimiter:
    MAX_REQUESTS_PER_MINUTE: int = 60

    def __init__(self, client_id:str, tier:str = "standard") -> None:
        self.client_id = client_id
        self.tier = tier
        self.request_count = 0

    def record_request(self) -> bool:
        if self.tier == "premium":
            max_requests = RateLimiter.MAX_REQUESTS_PER_MINUTE * 2
        elif self.tier == "standard":
            max_requests = RateLimiter.MAX_REQUESTS_PER_MINUTE
        else:
            max_requests = 0
        
        if self.request_count >= max_requests:
            return False
        self.request_count += 1
        return True