
from pathlib import Path
import re

path = Path("app/agents/residency_visa/service.py")
content = path.read_text(encoding="utf-8")

pattern = re.compile(r'("ru":\s*")([^"]*)(")')

fixed_count = 0


def repair(match):
    global fixed_count

    value = match.group(2)

    try:
        repaired = value.encode("cp1251").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return match.group(0)

    if repaired != value:
        fixed_count += 1

    return match.group(1) + repaired + match.group(3)


updated = pattern.sub(repair, content)
path.write_text(updated, encoding="utf-8")

print(f"Repaired Russian strings: {fixed_count}")
print("File saved as UTF-8.")
