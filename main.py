"""Run the mini-redis> prompt over the custom in-memory hash map."""

from json import dumps

from hash_map import HashMap

PROMPT = "mini-redis> "


def _wrong_arguments(command: str) -> str:
    return f"(error) ERR wrong number of arguments for '{command}' command"


def _parse_value(text: str) -> str | None:
    """Accept one token or one pair of double quotes around the whole value."""
    if text.startswith('"'):
        if len(text) >= 2 and text.find('"', 1) == len(text) - 1:
            return text[1:-1]
        return None
    return text if len(text.split()) == 1 else None


def _reply(store: HashMap, entered: str, arguments: list[str]) -> str:
    """Run one command and preserve the entered spelling in errors."""
    command = entered.upper()
    if command == "SET":
        if len(arguments) != 2:
            return _wrong_arguments(entered)
        value = _parse_value(arguments[1])
        if value is None:
            return _wrong_arguments(entered)
        store.put(arguments[0], value)
        return "OK"

    if command == "GET" or command == "DEL" or command == "EXISTS":
        if len(arguments) != 1:
            return _wrong_arguments(entered)
        key = arguments[0]
        if command == "GET":
            value = store.get(key)
            return "(nil)" if value is None else dumps(value, ensure_ascii=False)
        found = store.delete(key) if command == "DEL" else store.exists(key)
        return f"(integer) {int(found)}"

    if command == "DBSIZE" or command == "KEYS":
        if arguments:
            return _wrong_arguments(entered)
        if command == "DBSIZE":
            return f"(integer) {len(store)}"
        lines = (f"{number}. {dumps(key, ensure_ascii=False)}" for number, key in enumerate(store.keys(), 1))
        return "\n".join(lines) or "(empty array)"

    if command == "EXIT" or command == "QUIT":
        return _wrong_arguments(entered)
    return f"(error) ERR unknown command '{entered}'"


def main() -> None:
    """Read commands until exit, quit, or the input stream ends."""
    store = HashMap()
    while True:
        try:
            words = input(PROMPT).strip().split(maxsplit=2)
        except (EOFError, KeyboardInterrupt):
            return
        if not words:
            continue
        entered = words[0]
        command = entered.upper()
        if len(words) == 1 and (command == "EXIT" or command == "QUIT"):
            return
        print(_reply(store, entered, words[1:]))


if __name__ == "__main__":
    main()
