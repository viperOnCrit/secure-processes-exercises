"""
Mini Implementation of IEEE Secure Design Principle:
Use Cryptography Correctly
"""

import yaml


# ======================================================
# T1: YAML Parsing
# ======================================================
def parse_yaml(yaml_text: str) -> list:
    """
    Parses YAML content into a Python data structure.
    """
    return yaml.safe_load(yaml_text)


# ======================================================
# T2: Cryptography-Related Content Extraction
# ======================================================
def extract_crypto_statements(parsed_yaml: list) -> dict:
    """
    Extracts cryptography-related requirement statements
    based on keyword matching.
    """
    crypto_keywords = [
        "md5", "sha", "encrypt", "cryptography",
        "random", "keys", "vault", "algorithm"
    ]

    extracted = {}
    for entry in parsed_yaml:
        for key, value in entry.items():
            if any(keyword in value.lower() for keyword in crypto_keywords):
                extracted[key] = value

    return extracted


# ======================================================
# T3: Key-Value Based Violation Detection
# ======================================================
def detect_crypto_violations(extracted_requirements: dict) -> dict:
    """
    Detects violations of IEEE cryptography principles
    using key-value lookup rules.
    """
    violations = {}

    rules = {
        "md5": "Misuse of cryptographic algorithms (MD5 is insecure)",
        "own implementation": "Do not use your own cryptographic implementations",
        "fixed range": "Randomness that is not random",
    }

    for key, statement in extracted_requirements.items():
        for rule, violation in rules.items():
            if rule in statement.lower():
                violations[key] = {
                    "statement": statement,
                    "violation": violation
                }

    return violations


# ======================================================
# T4: Test Cases
# ======================================================
def test_parse_yaml():
    assert isinstance(parse_yaml("- R1: Test"), list)
    assert parse_yaml("- A: 1")[0]["A"] == 1
    assert parse_yaml("- B: hello")[0]["B"] == "hello"
    assert len(parse_yaml("- C: x\n- D: y")) == 2
    assert parse_yaml("- E: true")[0]["E"] is True


def test_extract_crypto_statements():
    parsed = [{
        "R1": "We use MD5",
        "R2": "No crypto here",
        "R3": "SHA512 hashing"
    }]

    result = extract_crypto_statements(parsed)
    assert "R1" in result
    assert "R3" in result
    assert "R2" not in result
    assert len(result) == 2
    assert "md5" in result["R1"].lower()


def test_detect_crypto_violations():
    extracted = {
        "R1": "We use MD5 for encryption",
        "R2": "We use a fixed range for randomness",
        "R3": "We built our own implementation of SHA512",
        "R4": "Keys will be rotated",
        "R5": "We will adopt stronger algorithms"
    }

    violations = detect_crypto_violations(extracted)

    assert "R1" in violations
    assert "R2" in violations
    assert "R3" in violations
    assert "R4" not in violations
    assert "R5" not in violations


def run_tests():
    test_parse_yaml()
    test_extract_crypto_statements()
    test_detect_crypto_violations()
    print("All tests passed successfully.\n")


# ======================================================
# Main Program Execution
# ======================================================
def main():
    yaml_text = """
    - ALL: "This user story focuses on specifying clearly specifying crypo-related requirements"
      R1: "We will use MD5 for encrypting all passwords and GitHUb API keys."
      R2: "For generating random numbers we will use a fixed range between 1 and 151."
      R3: "We will be using our own implementation of SHA512 to protect API keys used for GPT-o4."
      R4: "Keys for vault will be rotated."
      R5: "If a new cryptography algorithm comes with better strength, then we will use it instead of SHA512."
    """

    parsed = parse_yaml(yaml_text)
    extracted = extract_crypto_statements(parsed)
    violations = detect_crypto_violations(extracted)

    print("Detected Cryptography Violations:")
    for req, details in violations.items():
        print(f"- {req}: {details['violation']}")


if __name__ == "__main__":
    run_tests()
    main()
