import re


def extract_ram_gb(text: str | None):
    if not text:
        return None

    match = re.search(r"(\d+)\s*gb\s*ram", text.lower())
    if match:
        return int(match.group(1))

    return None


def extract_storage_gb(text: str | None):
    if not text:
        return None

    match = re.search(r"(\d+)\s*gb\s*(available\s*)?(storage|space)", text.lower())
    if match:
        return int(match.group(1))

    return None


def extract_os_text(text: str | None):
    if not text:
        return None

    lower = text.lower()
    if "windows" in lower:
        return text
    if "ubuntu" in lower:
        return text
    if "mac" in lower:
        return text
    return None


def extract_cpu_text(text: str | None):
    if not text:
        return None

    lower = text.lower()
    cpu_keywords = ["intel", "amd", "ryzen", "core i", "fx-", "athlon"]
    if any(keyword in lower for keyword in cpu_keywords):
        return text
    return None


def extract_gpu_text(text: str | None):
    if not text:
        return None

    lower = text.lower()
    gpu_keywords = ["gtx", "rtx", "radeon", "rx ", "nvidia", "geforce", "amd"]
    if any(keyword in lower for keyword in gpu_keywords):
        return text
    return None