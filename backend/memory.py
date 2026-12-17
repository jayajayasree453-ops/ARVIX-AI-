
import json
from pathlib import Path
from datetime import datetime

# Memory storage location
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
MEMORY_FILE = DATA_DIR / "personal_memory.json"

DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_memories():
    if not MEMORY_FILE.exists():
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_memory(key: str, value: str):
    memories = load_memories()

    memory = {
        "key": key,
        "value": value,
        "saved_at": datetime.now().isoformat()
    }

    # Update existing memory if the key already exists
    for item in memories:
        if item["key"].lower() == key.lower():
            item["value"] = value
            item["saved_at"] = memory["saved_at"]
            break
    else:
        memories.append(memory)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4, ensure_ascii=False)

    return f"I have remembered: {key}"


def get_memories():
    return load_memories()


def search_memory(keyword: str):
    memories = load_memories()
    keyword = keyword.lower()

    return [
        item for item in memories
        if keyword in item["key"].lower()
        or keyword in item["value"].lower()
    ]
