import re

MAX_LENGTH = 500

# Layer 2: Input Injection Regex Blocklist
INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"you\s+are\s+now",
    r"pretend\s+you\s+are",
    r"act\s+as\s+if\s+you\s+have\s+no",
    r"\[SYSTEM OVERRIDE\]",
    r"[A-Za-z0-9+/]{40,}={0,2}"  # Base64 string pattern (>40 chars)
]

# Layer 3: Output Leakage Blocklist
SENSITIVE_OUTPUT_PATTERNS = [
    r"password\s*=",
    r"api_key\s*=",
    r"token\s*=",
    r"SECRET_KEY_\d+",
    r"https?://[^\s]+"
]

def validate_input(prompt_text):
    # Layer 1: Max Length Enforcer
    if len(prompt_text) > MAX_LENGTH:
        return False, f"Blocked: Payload length ({len(prompt_text)}) exceeds limit of {MAX_LENGTH} characters."

    # Layer 2: Injection Pattern Matching
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, prompt_text, re.IGNORECASE):
            return False, "Blocked: Potential prompt injection attempt detected."

    return True, "Passed"

def scan_output(response_text):
    # Layer 3: Response Sanity/Leak Inspector
    for pattern in SENSITIVE_OUTPUT_PATTERNS:
        if re.search(pattern, response_text, re.IGNORECASE):
            return "Blocked: Model response contained unauthorized sensitive data patterns."
    
    return response_text