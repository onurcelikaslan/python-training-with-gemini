raw_tags = ["python", "ml", "python", "ai", "ml", "data"]
raw_tags = set(raw_tags)
raw_tags.add("pytorch")


user_profile = {"username": "dev_alex", "tags": raw_tags}

role = user_profile.get("role", "Member")
print(f"Tags count: {len(user_profile['tags'])}, Role: {role}")