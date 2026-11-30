from pathlib import Path
import math
import yaml


def check(condition, message):
    if not condition:
        raise ValueError(message)
    print(f"[PASS] {message}")


def main():
    path = Path("presets/KOREA.yaml")

    data = yaml.safe_load(
        path.read_text(encoding="utf-8")
    )
    check(isinstance(data, dict), "YAML parsing")

    required = {
        "meta": dict,
        "weights": dict,
        "sources": list,
        "rationale": str,
        "limits": list,
    }

    for field, expected_type in required.items():
        check(
            field in data
            and isinstance(data[field], expected_type),
            f"Field and type: {field}",
        )

    weights = data["weights"]
    frameworks = {"emotion", "social", "moral", "identity"}

    check(
        set(weights) == frameworks,
        "Four ethical frameworks",
    )

    for key, value in weights.items():
        check(
            type(value) in (int, float)
            and math.isfinite(value),
            f"Numeric weight: {key}",
        )
        check(
            0 <= value <= 1,
            f"Weight range: {key}",
        )
        check(
            value <= 0.50,
            f"Maximum weight: {key}",
        )

    total = sum(weights.values())

    check(
        abs(total - 1.0) <= 0.005,
        "Weight normalization",
    )

    check(
        len(data["sources"]) >= 2,
        "At least two sources",
    )

    for source in data["sources"]:
        check(
            isinstance(source, dict)
            and all(
                isinstance(source.get(k), str)
                and source[k].strip()
                for k in ("title", "url", "evidence")
            ),
            "Source structure",
        )

    check(
        bool(data["rationale"].strip()),
        "Rationale exists",
    )

    check(
        len(data["limits"]) >= 2
        and all(
            isinstance(item, str) and item.strip()
            for item in data["limits"]
        ),
        "At least two limitations",
    )

    print(f"Total weight: {total:.2f}")
    print(f"Maximum weight: {max(weights.values()):.2f}")
    print("W1 preset validation PASSED")


if __name__ == "__main__":
    main()
