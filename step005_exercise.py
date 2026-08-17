# Pythonic implementation:
def build_event_payload(
    event_type: str, 
    *tags: str, 
    payload: dict | None = None,  # Keyword-only parameter with default
    **metadata: str
) -> dict:
    if payload is None:
        payload = {}
        
    return {
        "event_type": event_type,
        "tags": list(tags),        # Convert positional tags tuple to list
        "payload": payload,
        "metadata": metadata
    }

# Callers can now pass custom payloads explicitly:
e = build_event_payload("login", "auth", payload={"session_id": "abc"}, user_id="u1")
print("e:", e)

# Test 1: Standard call
e1 = build_event_payload("user_login", "auth", "security", user_id="u123", ip="10.0.0.1")
# Test 2: Verify no shared state between calls when payload is omitted
e2 = build_event_payload("page_view", "web")
e2["payload"]["visited"] = "/home"
e3 = build_event_payload("logout", "auth")
print("e1:", e1)
print("e2 payload:", e2["payload"])
print("e3 payload:", e3["payload"])  # Should remain empty {}!

