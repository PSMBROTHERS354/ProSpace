import json

from app.models.requirements import GameRequirement
from app.services.requirement_parser import (
    extract_ram_gb,
    extract_storage_gb,
    extract_os_text,
    extract_cpu_text,
    extract_gpu_text,
)


def normalize(text: str | None) -> str:
    return (text or "").strip().lower()


def compare_text(user_value: str | None, required_text: str | None):
    if not user_value or not required_text:
        return "unknown"

    user_value_n = normalize(user_value)
    required_n = normalize(required_text)

    if user_value_n in required_n or required_n in user_value_n:
        return "match"

    user_words = set(user_value_n.split())
    req_words = set(required_n.split())
    overlap = user_words.intersection(req_words)

    if len(overlap) >= 2:
        return "approx_match"

    return "unknown"


def build_requirement_map(requirements: list[GameRequirement]):
    result = {
        "minimum": {"ram_gb": None, "storage_gb": None, "os": None, "cpu": None, "gpu": None},
        "recommended": {"ram_gb": None, "storage_gb": None, "os": None, "cpu": None, "gpu": None},
    }

    for req in requirements:
        req_type = (req.requirement_type or "").lower()
        raw_text = req.raw_text or ""

        bucket = "recommended" if "recommended" in req_type else "minimum"

        result[bucket]["ram_gb"] = result[bucket]["ram_gb"] or extract_ram_gb(raw_text)
        result[bucket]["storage_gb"] = result[bucket]["storage_gb"] or extract_storage_gb(raw_text)
        result[bucket]["os"] = result[bucket]["os"] or extract_os_text(raw_text)
        result[bucket]["cpu"] = result[bucket]["cpu"] or extract_cpu_text(raw_text)
        result[bucket]["gpu"] = result[bucket]["gpu"] or extract_gpu_text(raw_text)

    return result


def compare_against_level(pc_spec, reqs: dict):
    details = {}

    if reqs["ram_gb"] is None:
        details["ram"] = "unknown"
    elif pc_spec.ram_gb >= reqs["ram_gb"]:
        details["ram"] = "meets"
    else:
        details["ram"] = "fails"

    if reqs["storage_gb"] is None or pc_spec.storage_gb is None:
        details["storage"] = "unknown"
    elif pc_spec.storage_gb >= reqs["storage_gb"]:
        details["storage"] = "meets"
    else:
        details["storage"] = "fails"

    details["os"] = compare_text(pc_spec.os_name, reqs["os"])
    details["cpu"] = compare_text(pc_spec.cpu_name, reqs["cpu"])
    details["gpu"] = compare_text(pc_spec.gpu_name, reqs["gpu"])

    return details


def passes_level(details: dict):
    hard_fail_fields = ["ram", "storage"]
    if any(details.get(field) == "fails" for field in hard_fail_fields):
        return False

    if details.get("gpu") == "unknown" and details.get("cpu") == "unknown":
        return False

    return True


def summarize(result: str, details: dict):
    return f"Result: {result}. Details: {json.dumps(details)}"


def check_compatibility(pc_spec, requirements: list[GameRequirement]):
    req_map = build_requirement_map(requirements)

    recommended_details = compare_against_level(pc_spec, req_map["recommended"])
    minimum_details = compare_against_level(pc_spec, req_map["minimum"])

    if any(value is not None for value in req_map["recommended"].values()) and passes_level(recommended_details):
        return {
            "result": "can_run_recommended",
            "confidence": "medium",
            "summary": summarize("can_run_recommended", recommended_details),
            "details": recommended_details,
        }

    if any(value is not None for value in req_map["minimum"].values()) and passes_level(minimum_details):
        return {
            "result": "can_run_minimum",
            "confidence": "medium",
            "summary": summarize("can_run_minimum", minimum_details),
            "details": minimum_details,
        }

    return {
        "result": "unknown_or_not_supported",
        "confidence": "low",
        "summary": summarize("unknown_or_not_supported", minimum_details),
        "details": minimum_details,
    }