logs = [
    ("api-server-1", 120),
    ("api-server-2", 450),
    ("db-primary", 80),
    ("cache-node", 550),
    ("auth-service", 95),
]

for index, (server_name, latency) in enumerate(logs, start=1):
    if latency > 400:
        print(f"[CRITICAL] {index}. {server_name} response time is HIGH ({latency}ms)")
    if latency > 500:
        break
else:
    print("All nodes operating under threshold")
    

