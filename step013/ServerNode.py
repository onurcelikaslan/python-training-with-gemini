from json import encoder
from json import encoder
from dataclasses import field
from dataclasses import dataclass

@dataclass(frozen=True)
class ServerNode:
    node_id: str
    host:str
    port:int = 8080
    tags: list[str] = field(default_factory=list, hash=False, compare=False)
    is_healthy: bool = True

    def connection_url(self) -> str:
        return f"http://{self.host}:{self.port}"
    
node1 = ServerNode(node_id="web01", host="web01.example.com", tags=["web", "ssl"])
node2 = ServerNode(node_id="api-01", host="api.example.com", tags=["api"])

# node1.is_healthy = False

print(node1)
print(node2)