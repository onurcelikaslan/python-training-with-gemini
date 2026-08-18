class PacketBuffer:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.packets: list[str] = []
    
    def add_packet(self, packet:str) -> bool:
        if len(self.packets) < self.capacity:
            self.packets.append(packet)
            return True
        return False

    def __len__(self) -> int:
        return len(self.packets)    

    def __getitem__(self, index: int) -> str:  
        return self.packets[index]
    
    def __repr__(self) -> str: 
        return f"PacketBuffer(capacity={self.capacity}, count={len(self.packets)})"

    def __bool__(self) -> bool:
        return bool(self.packets)
