# /// script
# dependencies = [
#   "httpx",
# ]
# ///
# pyrefly: ignore [missing-import]
import httpx

def main() -> None:
    # Disable SSL verification for corporate proxy environments:
    resp = httpx.get("https://httpbin.org/get", params={"step": "022"}, verify=False)
    data = resp.json()
    print("Status:", resp.status_code)
    print("Args received by server:", data["args"])

if __name__ == "__main__":
    main()