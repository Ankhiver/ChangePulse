def normalize_text(text: str) -> str:
    """
    Normalize text so small whitespace differences do not trigger changes.

    Rules:
    - trim each line
    - collapse multiple spaces inside a line
    - remove empty lines
    - keep lines (join with '\\n') so diff is readable
    """
    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:
        stripped_line = line.strip()
        joined_line = " ".join(stripped_line.split())
        if len(joined_line) > 0:
            cleaned_lines.append(joined_line)

    return "\n".join(cleaned_lines)