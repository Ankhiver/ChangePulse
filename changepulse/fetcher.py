from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import socket

MAX_BYTES = 1_000_000

def fetch_text(url: str, timeout_s: int = 10, debug: bool = False) -> tuple[bool, str]:
    if not url.startswith(("http://", "https://")):
        return (False, "URL must start with http:// or https://")
    
    req = Request(url, headers={"User-Agent": "ChangePulse/0.1"})

    try:
        with urlopen(req, timeout=timeout_s) as resp:
            data = resp.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                return (False, f"Response too large (>{MAX_BYTES} bytes)")
        
            text = data.decode("utf-8", errors="replace")

            if debug:
                print(f"DEBUG fetch_text: downloaded {len(data)} bytes")

            return (True, text)

    except HTTPError as e:
        return (False, f"HTTP error: {e.code} {e.reason}")
    except URLError as e:
        return (False, f"Network error: {e.reason}")
    except socket.timeout:
        return (False, "Timeout")
    except Exception as e:
        return (False, f"Unexpected error: {e}")