import difflib
from changepulse.fetcher import fetch_text
from changepulse.fingerprint import fingerprint
from changepulse.state import load_state, save_state
from changepulse.normalize import normalize_text

STATE_TEXT_MAX = 4000
DIFF_MAX_LINES = 25

def check_once(url: str, state_path: str) -> bool | None:
    """
    Returns:
    - True  -> change detected
    - False -> no change (or baseline initialized)
    - None  -> fetch error
    """
    ok, result = fetch_text(url, debug=False)
    if not ok:
        print(f"ERROR: {result}")
        return None
    
    normalized = normalize_text(result)
    current_text = normalized[:STATE_TEXT_MAX]
    current_hash = fingerprint(current_text)

    state = load_state(state_path)
    last_hash = state.get("last_hash", "")
    last_text = state.get("last_text", "")

    if not last_hash:
        print("INIT: baseline saved")
        save_state(state_path, {"last_hash": current_hash, "last_text": current_text})
        return False
    
    if current_hash == last_hash:
        print("NO CHANGE")
        save_state(state_path, {"last_hash": current_hash, "last_text": current_text})
        return False

    print("CHANGE DETECTED (short diff):")

    old_lines = last_text.splitlines()
    new_lines = current_text.splitlines()

    diff_iter = difflib.unified_diff(
        old_lines,
        new_lines,
        fromfile="before",
        tofile="after",
        lineterm="",
    )

    for i, line in enumerate(diff_iter):
        if i >= DIFF_MAX_LINES:
            break
        print(line)

    save_state(state_path, {"last_hash": current_hash, "last_text": current_text})
    return True