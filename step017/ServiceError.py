class ServiceError(Exception):
    pass

class ResourceNotFoundError(ServiceError):
    def __init__(self, resource_type: str, resource_id: str):
        self.resource_type = resource_type
        self.resource_id = resource_id
        super().__init__(
            f"{resource_type} with ID '{resource_id}' was not found."
        )

def fetch_database_record(records: dict[str, str], record_id: str) -> str:
    try:
        return records[record_id]
    except KeyError as e:
        raise ResourceNotFoundError("database", record_id) from e

def safe_fetch_record(records: dict[str, str], record_id: str) -> str:
    try:
        data = fetch_database_record(records, record_id)
    except ResourceNotFoundError:
        return "DEFAULT_FALLBACK"
    else :
        return data
    finally:
        print(f"[Audit] Lookup completed for: {record_id}")

print(safe_fetch_record({"1": "A"}, "2"))