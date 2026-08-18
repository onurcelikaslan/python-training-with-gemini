def calculate_uptime(seconds: float) -> str:  
    total_seconds = int(seconds)
    minutes, _ = divmod(total_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    return f"{days}d {hours}h {minutes}m"

def get_system_status() -> dict[str, str]:
    return{
        "status" : "HEALTHY",
        "uptime": calculate_uptime(90060)
    }

if __name__ == "__main__":
    status = get_system_status()
    print(f"[CLI Check] System Status: {status['status']} | Uptime: {status['uptime']}")