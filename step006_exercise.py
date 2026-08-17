raw_users = [
    {"id": 1, "name": "Alice", "role": "admin", "active": True},
    {"id": 2, "name": "Bob", "role": "user", "active": False},
    {"id": 3, "name": "Charlie", "role": "admin", "active": True},
    {"id": 4, "name": "Diana", "role": "user", "active": True},
]


active_admin_names = [ user["name"].upper() 
                       for user in raw_users 
                    if user["role"] == "admin" and user["active"]]


user_lookup = {user["id"]: user["name"] for user in raw_users if user["active"]}

roles_set = { user["role"] for user in raw_users}
