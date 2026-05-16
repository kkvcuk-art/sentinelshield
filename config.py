LOG_FILE = "logs/security.log"

ATTACK_RULES = {
    "SQL_INJECTION": r"('|--|\bor\b|\band\b)",
    "XSS": r"<script>|onerror|onload",
    "DIRECTORY_TRAVERSAL": r"\.\./",
    "COMMAND_INJECTION": r";|\|\|"
}
