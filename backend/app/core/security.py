import base64
import datetime as dt
import hashlib
import hmac
import os
import uuid

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from jwt import PyJWTError

from app.core.config import settings

_hasher = PasswordHasher()
JWT_ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password_hash, password)
    except VerifyMismatchError:
        return False


def is_argon2_hash(val: str) -> bool:
    """Return True if string conforms to standard Argon2 hash prefix."""
    return val.startswith("$argon2id$") or val.startswith("$argon2i$")



def _aes_key() -> bytes:
    # Section 7.4 field-level encryption key. No row uses this yet
    # (complainant identity encryption is Phase 3, case_parties) — kept
    # here so the key-rotation job this phase builds has a real key.
    return base64.urlsafe_b64decode(settings.identifier_encryption_key)


def encrypt_field(plaintext: str) -> bytes:
    aesgcm = AESGCM(_aes_key())
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)
    return nonce + ciphertext


def decrypt_field(blob: bytes) -> str:
    aesgcm = AESGCM(_aes_key())
    nonce, ciphertext = blob[:12], blob[12:]
    return aesgcm.decrypt(nonce, ciphertext, None).decode("utf-8")


def is_password_complex(password: str) -> bool:
    """Check if password satisfies length requirements (minimum 8 chars)."""
    return len(password) >= 8


def blind_index(value: str) -> str:
    """HMAC-SHA-256 blind index for searchable encrypted fields — never
    plain SHA-256 (a prior build's defect, see docs/decision-log.md)."""
    key = settings.identifier_fingerprint_key.encode("utf-8")
    return hmac.new(key, value.encode("utf-8"), hashlib.sha256).hexdigest()


def create_access_token(*, user_id: uuid.UUID, role: str) -> str:
    """Deliberately does NOT embed bureau/region assignments: those are
    looked up fresh from the DB on every request (core/deps.py) so a
    reassignment takes effect on the next request, not only after the
    access token expires (Section 4.2)."""
    now = dt.datetime.now(dt.UTC)
    payload = {
        "sub": str(user_id),
        "role": role,
        "iat": now,
        "exp": now + dt.timedelta(minutes=settings.access_token_ttl_minutes),
        "type": "access",
    }
    return jwt.encode(payload, settings.app_secret_key, algorithm=JWT_ALGORITHM)


def create_refresh_token(*, family_id: uuid.UUID, version: int) -> str:
    now = dt.datetime.now(dt.UTC)
    payload = {
        "family": str(family_id),
        "version": version,
        "iat": now,
        "exp": now + dt.timedelta(days=settings.refresh_token_ttl_days),
        "type": "refresh",
    }
    return jwt.encode(payload, settings.app_secret_key, algorithm=JWT_ALGORITHM)


def create_step_up_token(*, user_id: uuid.UUID) -> str:
    """Section 4.1 step-up re-authentication: a short-lived claim proving
    TOTP (or, on mobile, biometric) was freshly re-verified, required by
    sensitive endpoints (transfer, escalation, disposal, confidential
    export, role change — enforced as those features are built)."""
    now = dt.datetime.now(dt.UTC)
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + dt.timedelta(minutes=settings.step_up_ttl_minutes),
        "type": "step_up",
    }
    return jwt.encode(payload, settings.app_secret_key, algorithm=JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.app_secret_key, algorithms=[JWT_ALGORITHM])
    except PyJWTError as exc:
        raise ValueError("invalid token") from exc


def generate_csrf_token() -> str:
    return base64.urlsafe_b64encode(os.urandom(32)).decode().rstrip("=")


def verify_csrf_token(token_a: str, token_b: str) -> bool:
    """Constant-time comparison for CSRF tokens to prevent timing attacks."""
    if not token_a or not token_b:
        return False
    return hmac.compare_digest(token_a.encode("utf-8"), token_b.encode("utf-8"))


def generate_nonce(length: int = 16) -> str:
    """Generate a secure cryptographically random URL-safe nonce."""
    return base64.urlsafe_b64encode(os.urandom(length)).decode().rstrip("=")


def safe_str_compare(a: str, b: str) -> bool:
    """Constant-time string comparison for security-sensitive tokens."""
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


def is_valid_token_type(payload: dict, expected_type: str) -> bool:
    """Check if token claims payload matches the expected token type."""
    return payload.get("type") == expected_type


def get_token_subject(payload: dict) -> str | None:
    """Extract user/subject identifier from token payload."""
    return payload.get("sub")


def get_token_role(payload: dict) -> str | None:
    """Extract role claim from token payload."""
    return payload.get("role")


def is_token_expired(payload: dict) -> bool:
    """Check if token payload has passed its expiration timestamp."""
    exp = payload.get("exp")
    if exp is None:
        return False
    if isinstance(exp, (int, float)):
        exp_dt = dt.datetime.fromtimestamp(exp, tz=dt.UTC)
    elif isinstance(exp, dt.datetime):
        exp_dt = exp
    else:
        return False
    return dt.datetime.now(dt.UTC) > exp_dt


def get_token_family_id(payload: dict) -> str | None:
    """Extract family identifier claim from refresh token payload."""
    return payload.get("family")


def mask_email(email: str) -> str:
    """Mask email for privacy-safe logging/audit displays (e.g. j***n@domain.com)."""
    if "@" not in email:
        return "***"
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        masked_local = local[0] + "*"
    else:
        masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
    return f"{masked_local}@{domain}"


def truncate_for_log(val: str, max_len: int = 64) -> str:
    """Truncate potentially sensitive or long tokens for safe log inclusion."""
    if len(val) <= max_len:
        return val
    return val[:max_len] + "…"


def is_valid_uuid(val: str) -> bool:
    """Return True if string conforms to standard UUID representation."""
    try:
        uuid.UUID(str(val))
        return True
    except (ValueError, AttributeError, TypeError):
        return False


def generate_secure_random_string(length: int = 32) -> str:
    """Generate a cryptographically secure random alphanumeric string."""
    import secrets
    import string

    chars = string.ascii_letters + string.digits
    return "".join(secrets.choice(chars) for _ in range(length))


def is_valid_sha256_hex(val: str) -> bool:
    """Return True if string is a valid 64-character hexadecimal SHA-256 digest."""
    if not isinstance(val, str) or len(val) != 64:
        return False
    return all(c in "0123456789abcdefABCDEF" for c in val)


def sanitize_alphanumeric_code(code: str) -> str:
    """Strip whitespace and non-alphanumeric characters for clean verification codes/IDs."""
    import re

    return re.sub(r"[^A-Za-z0-9]", "", code)


def is_valid_email_format(email: str) -> bool:
    """Return True if email string matches general user email address format."""
    import re

    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email.strip()))


def mask_phone_number(phone: str) -> str:
    """Mask phone number for privacy-safe displays (e.g. ******7890)."""
    clean = phone.strip()
    if len(clean) <= 4:
        return "****"
    return f"{'*' * (len(clean) - 4)}{clean[-4:]}"


def is_valid_hex_color(color: str) -> bool:
    """Return True if string is a valid 3- or 6-digit hex color starting with '#'."""
    import re

    return bool(re.match(r"^#(?:[0-9a-fA-F]{3}){1,2}$", color.strip()))


def sanitize_sql_like_pattern(pattern: str) -> str:
    """Escape special SQL wildcard characters (%, _, \\) for safe LIKE pattern matching."""
    return pattern.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def generate_case_tracking_code(prefix: str = "CASE", length: int = 8) -> str:
    """Generate an alphanumeric reference tracking code (e.g. CASE-AB12CD34)."""
    import secrets
    import string

    chars = string.ascii_uppercase + string.digits
    suffix = "".join(secrets.choice(chars) for _ in range(length))
    return f"{prefix.strip().upper()}-{suffix}"


def mask_account_number(acc: str) -> str:
    """Mask account/disbursement number for privacy (e.g. *******1234)."""
    clean = acc.strip()
    if len(clean) <= 4:
        return "****"
    return f"{'*' * (len(clean) - 4)}{clean[-4:]}"


def normalize_case_number(case_num: str) -> str:
    """Normalize a case number by trimming whitespace and converting to uppercase."""
    return case_num.strip().upper()


def is_valid_matter_type_format(matter_type: str) -> bool:
    """Validate whether matter type adheres to lowercase identifier conventions (e.g. norm_violation)."""
    import re

    return bool(re.match(r"^[a-z][a-z0-9_]*$", matter_type.strip()))


def normalize_bureau_code(code: str) -> str:
    """Normalize a bureau identifier code by trimming whitespace and converting to uppercase."""
    return code.strip().upper()


def is_valid_phone_format(phone: str) -> bool:
    """Return True if string conforms to standard Indian mobile number format (+91 or 10 digits)."""
    import re

    return bool(re.match(r"^(?:\+91[\-\s]?)?[6-9]\d{9}$", phone.strip()))


def mask_permanent_id(permanent_id: str) -> str:
    """Mask institution permanent identifier for safe audit display (e.g. 1-***567)."""
    clean = permanent_id.strip()
    if len(clean) <= 4:
        return "****"
    return f"{clean[:2]}{'*' * (len(clean) - 5)}{clean[-3:]}"


def is_valid_permanent_id_format(permanent_id: str) -> bool:
    """Validate whether an institution permanent ID complies with the 1-XXXXXX format."""
    import re

    return bool(re.match(r"^1-\d{6,12}$", permanent_id.strip()))


def normalize_district_name(district: str) -> str:
    """Normalize district name to standard Title Case with trimmed whitespace."""
    return district.strip().title()


def is_valid_academic_year_format(ay: str) -> bool:
    """Validate whether an academic year string conforms to YYYY-YY or YYYY-YYYY format."""
    import re

    return bool(re.match(r"^\d{4}-\d{2,4}$", ay.strip()))


def normalize_state_name(state: str) -> str:
    """Normalize state/union territory name to standard Title Case with trimmed whitespace."""
    return state.strip().title()


def is_valid_pincode_format(pincode: str) -> bool:
    """Validate whether postal PIN code conforms to standard 6-digit Indian PIN format."""
    import re

    return bool(re.match(r"^[1-9]\d{5}$", pincode.strip()))


def normalize_search_query(query: str) -> str:
    """Normalize user search query by collapsing consecutive whitespace and trimming."""
    return " ".join(query.strip().split())


def is_valid_resolution_reason_format(reason: str) -> bool:
    """Validate whether resolution reason code matches standard snake_case slug format."""
    import re

    return bool(re.match(r"^[a-z][a-z0-9_]*$", reason.strip()))


def sanitize_filename(filename: str) -> str:
    """Strip path separators and unsafe characters from an uploaded filename."""
    import os
    import re

    base = os.path.basename(filename.strip())
    return re.sub(r"[^A-Za-z0-9._-]", "_", base)


def is_valid_slug_format(slug: str) -> bool:
    """Validate whether string conforms to lowercase hyphenated URL slug format."""
    import re

    return bool(re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", slug.strip()))


def normalize_whitespace(text: str) -> str:
    """Collapse consecutive whitespace characters into single spaces and strip ends."""
    return " ".join(text.split())


def is_valid_ifsc_format(ifsc: str) -> bool:
    """Validate whether string conforms to standard 11-character Indian IFSC format."""
    import re

    return bool(re.match(r"^[A-Z]{4}0[A-Z0-9]{6}$", ifsc.strip().upper()))


def mask_aadhaar_number(aadhaar: str) -> str:
    """Mask Aadhaar number leaving only the final 4 digits visible."""
    digits = "".join(ch for ch in aadhaar if ch.isdigit())
    if len(digits) != 12:
        return "****"
    return f"XXXX-XXXX-{digits[-4:]}"


def is_valid_year_format(year: str) -> bool:
    """Validate whether string represents a 4-digit calendar year in 1900-2099."""
    import re

    return bool(re.match(r"^(19|20)\d{2}$", year.strip()))


def is_valid_gstin_format(gstin: str) -> bool:
    """Validate whether string conforms to standard 15-character Indian GSTIN format."""
    import re

    return bool(re.match(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$", gstin.strip().upper()))


def is_valid_pan_format(pan: str) -> bool:
    """Validate whether string conforms to standard 10-character Indian PAN format."""
    import re

    return bool(re.match(r"^[A-Z]{5}[0-9]{4}[A-Z]$", pan.strip().upper()))


def mask_pan_number(pan: str) -> str:
    """Mask PAN number leaving only first 2 and last 2 characters visible."""
    cleaned = pan.strip().upper()
    if len(cleaned) != 10:
        return "****"
    return f"{cleaned[:2]}******{cleaned[-2:]}"


def normalize_email(email: str) -> str:
    """Normalize email address by trimming surrounding whitespace and lowercasing."""
    return email.strip().lower()


def is_valid_url_scheme_https(url: str) -> bool:
    """Return True if URL begins with a valid HTTPS scheme."""
    return url.strip().lower().startswith("https://")


def mask_gstin_number(gstin: str) -> str:
    """Mask GSTIN leaving only the 2-digit state code and final 3 characters visible."""
    cleaned = gstin.strip().upper()
    if len(cleaned) != 15:
        return "****"
    return f"{cleaned[:2]}**********{cleaned[-3:]}"


def strip_control_characters(text: str) -> str:
    """Remove non-printable ASCII control characters while preserving tabs and newlines."""
    return "".join(ch for ch in text if ord(ch) >= 32 or ch in "\n\r\t")


def is_valid_iso_date_format(value: str) -> bool:
    """Validate whether string conforms to YYYY-MM-DD calendar date format."""
    import re

    return bool(re.match(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$", value.strip()))


def is_valid_totp_code_format(code: str) -> bool:
    """Validate whether string conforms to a 6-digit numeric TOTP token."""
    import re

    return bool(re.match(r"^\d{6}$", code.strip()))


def mask_ifsc_code(ifsc: str) -> str:
    """Mask IFSC code leaving bank prefix and final 2 branch characters visible."""
    cleaned = ifsc.strip().upper()
    if len(cleaned) != 11:
        return "****"
    return f"{cleaned[:4]}*****{cleaned[-2:]}"


def truncate_with_ellipsis(text: str, max_len: int = 80) -> str:
    """Truncate text to max_len characters, appending ellipsis when shortened."""
    if max_len < 4 or len(text) <= max_len:
        return text[:max(0, max_len)]
    return f"{text[:max_len - 3]}..."


def is_valid_port_number(port: int) -> bool:
    """Return True if port is a valid TCP/UDP port number between 1 and 65535."""
    return isinstance(port, int) and not isinstance(port, bool) and 1 <= port <= 65535


def is_valid_ipv4_address(addr: str) -> bool:
    """Return True if addr is a valid IPv4 address string."""
    import ipaddress

    try:
        ipaddress.IPv4Address(addr.strip())
        return True
    except ValueError:
        return False


def mask_ipv4_address(addr: str) -> str:
    """Mask the last two octets of an IPv4 address for privacy-safe logging."""
    if not is_valid_ipv4_address(addr):
        return "*.*.*.*"
    parts = addr.strip().split(".")
    return f"{parts[0]}.{parts[1]}.*.*"


def is_non_empty_string(value: object) -> bool:
    """Return True if value is a string containing at least one non-whitespace character."""
    return isinstance(value, str) and bool(value.strip())


def sanitize_header_value(value: str) -> str:
    """Remove CR and LF characters to prevent HTTP header injection."""
    return value.replace("\r", "").replace("\n", "").strip()


def is_valid_base64_string(value: str) -> bool:
    """Return True if value is a valid non-empty Base64-encoded string."""
    import base64
    import binascii

    cleaned = value.strip()
    if not cleaned:
        return False
    try:
        base64.b64decode(cleaned, validate=True)
        return True
    except (binascii.Error, ValueError):
        return False


def redact_bearer_token(header_value: str) -> str:
    """Redact the credential portion of an Authorization Bearer header for safe logging."""
    stripped = header_value.strip()
    if stripped.lower().startswith("bearer "):
        return "Bearer ****"
    return "****"


def is_valid_indian_mobile_number(phone: str) -> bool:
    """Validate whether string matches a 10-digit Indian mobile number (with optional +91)."""
    import re

    compact = re.sub(r"[\s-]+", "", phone.strip())
    return bool(re.match(r"^(\+91)?[6-9]\d{9}$", compact))


def normalize_indian_mobile_number(phone: str) -> str:
    """Normalize Indian mobile number to canonical 10-digit string when valid."""
    import re

    compact = re.sub(r"[\s-]+", "", phone.strip())
    if compact.startswith("+91") and len(compact) == 13:
        return compact[3:]
    return compact


def is_valid_url_path_safe(path: str) -> bool:
    """Return True if path contains no directory traversal segments or null bytes."""
    if "\x00" in path:
        return False
    parts = [p for p in path.replace("\\", "/").split("/") if p]
    return ".." not in parts


def mask_token_prefix(token: str) -> str:
    """Mask a secret token leaving only the first 4 characters visible."""
    cleaned = token.strip()
    if len(cleaned) < 6:
        return "****"
    return f"{cleaned[:4]}****"


def is_valid_utc_offset_minutes(offset: int) -> bool:
    """Return True if offset is an integer UTC offset within [-720, 840] minutes."""
    return isinstance(offset, int) and not isinstance(offset, bool) and -720 <= offset <= 840


def normalize_tag_slug(tag: str) -> str:
    """Normalize arbitrary tag label into a lowercase hyphenated slug."""
    import re

    return re.sub(r"[^a-z0-9-]+", "-", tag.strip().lower()).strip("-")


def is_valid_http_method(method: str) -> bool:
    """Return True if method is a standard HTTP request method."""
    return method.strip().upper() in ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS")


def mask_secret_key(secret: str) -> str:
    """Mask secret key leaving only the final 4 characters visible."""
    cleaned = secret.strip()
    if len(cleaned) < 8:
        return "****"
    return f"****{cleaned[-4:]}"


def is_valid_semantic_version(version: str) -> bool:
    """Validate whether string conforms to MAJOR.MINOR.PATCH semantic version format."""
    import re

    return bool(re.match(r"^\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?$", version.strip()))


def strip_html_tags(text: str) -> str:
    """Remove inline HTML/XML tag markup from plain-text display fields."""
    import re

    return re.sub(r"<[^>]+>", "", text)


def is_valid_hex_string(value: str) -> bool:
    """Return True if value is a non-empty hexadecimal string."""
    import re

    return bool(re.match(r"^[0-9a-fA-F]+$", value.strip()))


def mask_api_key(api_key: str) -> str:
    """Mask API key leaving only the first 4 and final 4 characters visible."""
    cleaned = api_key.strip()
    if len(cleaned) < 10:
        return "****"
    return f"{cleaned[:4]}****{cleaned[-4:]}"


def is_valid_positive_int(value: object) -> bool:
    """Return True if value is a strictly positive integer (excluding bool)."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def normalize_csv_cell(value: str) -> str:
    """Neutralize leading spreadsheet formula characters in exported CSV cells."""
    if value and value[0] in ("=", "+", "-", "@"):
        return f"'{value}"
    return value


def is_valid_non_negative_int(value: object) -> bool:
    """Return True if value is a non-negative integer (excluding bool)."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def is_valid_ascii_alphanumeric(value: str) -> bool:
    """Return True if value contains only ASCII letters and digits."""
    import re

    return bool(re.match(r"^[A-Za-z0-9]+$", value.strip()))


def collapse_newlines(text: str) -> str:
    """Collapse three or more consecutive newlines into a double newline."""
    import re

    return re.sub(r"(\r\n|\r|\n){3,}", "\n\n", text)


def is_valid_bearer_header(header: str) -> bool:
    """Return True if Authorization header contains a non-empty Bearer token."""
    stripped = header.strip()
    return len(stripped) > 7 and stripped[:7].lower() == "bearer " and bool(stripped[7:].strip())


def is_valid_ipv6_address(addr: str) -> bool:
    """Return True if addr is a valid IPv6 address string."""
    import ipaddress

    try:
        ipaddress.IPv6Address(addr.strip())
        return True
    except ValueError:
        return False


def mask_phone_last_four(phone: str) -> str:
    """Mask phone digits leaving only the final 4 digits visible."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    if len(digits) < 4:
        return "****"
    return f"******{digits[-4:]}"


def is_valid_percentage(value: object) -> bool:
    """Return True if value is a numeric percentage within [0, 100]."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value <= 100


def normalize_whitespace_lines(text: str) -> str:
    """Trim each non-empty line and drop blank lines."""
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def is_valid_uuid_v4_format(value: str) -> bool:
    """Return True if value is a valid RFC 4122 version-4 UUID string."""
    import uuid

    try:
        parsed = uuid.UUID(value.strip(), version=4)
        return parsed.version == 4
    except (ValueError, AttributeError):
        return False


def mask_email_local_part(email: str) -> str:
    """Mask email local part keeping only first character and full domain."""
    cleaned = email.strip()
    if "@" not in cleaned:
        return "***"
    local, domain = cleaned.split("@", 1)
    prefix = local[0] if local else "*"
    return f"{prefix}***@{domain}"


def is_valid_domain_name(domain: str) -> bool:
    """Validate whether string conforms to standard DNS hostname format."""
    import re

    pattern = r"^[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)+$"
    return bool(re.match(pattern, domain.strip()))


def sanitize_log_message(message: str) -> str:
    """Replace CR, LF, and tab characters with spaces to prevent log injection."""
    return message.replace("\r", " ").replace("\n", " ").replace("\t", " ").strip()


def is_valid_sha1_hex(digest: str) -> bool:
    """Return True if digest is a 40-character hexadecimal SHA-1 string."""
    import re

    return bool(re.match(r"^[0-9a-fA-F]{40}$", digest.strip()))


def is_valid_md5_hex(digest: str) -> bool:
    """Return True if digest is a 32-character hexadecimal MD5 string."""
    import re

    return bool(re.match(r"^[0-9a-fA-F]{32}$", digest.strip()))


def mask_ip_address_generic(addr: str) -> str:
    """Mask IPv4 or IPv6 address for privacy-preserving audit logs."""
    if is_valid_ipv4_address(addr):
        return mask_ipv4_address(addr)
    if is_valid_ipv6_address(addr):
        parts = addr.strip().split(":")
        prefix = ":".join(parts[:2]) if len(parts) >= 2 else parts[0]
        return f"{prefix}::*"
    return "***"


def strip_query_params(url: str) -> str:
    """Remove query string and URL fragment from a URL for safe logging."""
    return url.split("?", 1)[0].split("#", 1)[0]


def is_valid_sha512_hex(digest: str) -> bool:
    """Return True if digest is a 128-character hexadecimal SHA-512 string."""
    import re

    return bool(re.match(r"^[0-9a-fA-F]{128}$", digest.strip()))


def mask_iban_or_upi_id(upi_id: str) -> str:
    """Mask UPI handle leaving first 2 local characters and provider suffix visible."""
    cleaned = upi_id.strip()
    if "@" not in cleaned:
        return "****"
    local, handle = cleaned.split("@", 1)
    prefix = local[:2] if len(local) >= 2 else "*"
    return f"{prefix}***@{handle}"


def is_valid_boolean_string(val: str) -> bool:
    """Return True if val is a recognized boolean string literal."""
    return val.strip().lower() in ("true", "false", "1", "0", "yes", "no")


def parse_boolean_string(val: str) -> bool:
    """Parse common truthy boolean string literals into a Python bool."""
    return val.strip().lower() in ("true", "1", "yes")


def is_valid_mac_address(mac: str) -> bool:
    """Return True if mac conforms to standard colon or hyphen separated MAC-48 format."""
    import re

    return bool(re.match(r"^([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}$", mac.strip()))


def mask_credit_card_number(card: str) -> str:
    """Mask payment card digits leaving only the final 4 digits visible."""
    digits = "".join(ch for ch in card if ch.isdigit())
    if not (13 <= len(digits) <= 19):
        return "****"
    return f"****-****-****-{digits[-4:]}"


def is_valid_jwt_structure(token: str) -> bool:
    """Return True if token has three non-empty base64url-safe dot-separated segments."""
    import re

    parts = token.strip().split(".")
    if len(parts) != 3:
        return False
    return all(bool(re.match(r"^[A-Za-z0-9_-]+$", p)) for p in parts)


def normalize_phone_digits(phone: str) -> str:
    """Extract only numeric digit characters from a phone number string."""
    return "".join(ch for ch in phone if ch.isdigit())


def is_valid_base64url_string(value: str) -> bool:
    """Return True if value matches URL-safe Base64 character set."""
    import re

    return bool(re.match(r"^[A-Za-z0-9_-]+={0,2}$", value.strip()))


def mask_ssn_or_id_tail(identifier: str) -> str:
    """Mask an identifier string leaving only the final 4 characters visible."""
    cleaned = identifier.strip()
    if len(cleaned) < 6:
        return "****"
    return f"****{cleaned[-4:]}"


def is_valid_port_range_string(port_str: str) -> bool:
    """Return True if port_str parses as an integer TCP/UDP port in [1, 65535]."""
    cleaned = port_str.strip()
    if not cleaned.isdigit():
        return False
    return 1 <= int(cleaned) <= 65535


def strip_leading_slash(path: str) -> str:
    """Remove leading forward slashes from a relative route or object key."""
    return path.lstrip("/")


def is_valid_http_or_https_url(url: str) -> bool:
    """Return True if URL begins with an http:// or https:// scheme."""
    lowered = url.strip().lower()
    return lowered.startswith("https://") or lowered.startswith("http://")


def mask_username(username: str) -> str:
    """Mask username leaving only the first 2 characters visible."""
    cleaned = username.strip()
    if len(cleaned) <= 2:
        return "***"
    return f"{cleaned[:2]}***"


def is_valid_latitude(lat: object) -> bool:
    """Return True if lat is a numeric geographic latitude in [-90.0, 90.0]."""
    return isinstance(lat, (int, float)) and not isinstance(lat, bool) and -90.0 <= lat <= 90.0


def is_valid_longitude(lon: object) -> bool:
    """Return True if lon is a numeric geographic longitude in [-180.0, 180.0]."""
    return isinstance(lon, (int, float)) and not isinstance(lon, bool) and -180.0 <= lon <= 180.0


def is_valid_aadhaar_format(aadhaar: str) -> bool:
    """Validate whether string conforms to standard 12-digit Indian Aadhaar format."""
    digits = "".join(ch for ch in aadhaar if ch.isdigit())
    return len(digits) == 12 and digits[0] not in ("0", "1")


def is_valid_passport_format_india(passport: str) -> bool:
    """Validate whether string conforms to standard 8-character Indian passport format."""
    import re

    return bool(re.match(r"^[A-PR-WY][1-9]\d{6}$", passport.strip().upper()))


def sanitize_search_term(term: str) -> str:
    """Strip SQL wildcard characters and normalize whitespace in user search terms."""
    cleaned = term.replace("%", "").replace("_", "").replace("\\", "")
    return " ".join(cleaned.split())


def is_valid_utc_timestamp_string(value: str) -> bool:
    """Return True if value parses as a valid ISO-8601 timestamp string."""
    from datetime import datetime

    try:
        datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def is_valid_iso_datetime_string(value: str) -> bool:
    """Return True if value parses as an ISO-8601 datetime string (with time component)."""
    from datetime import datetime

    cleaned = value.strip()
    if len(cleaned) <= 10:
        return False
    try:
        datetime.fromisoformat(cleaned.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def mask_bank_account_tail(account: str) -> str:
    """Mask bank account digits leaving only the final 4 digits visible."""
    digits = "".join(ch for ch in account if ch.isdigit())
    if len(digits) < 6:
        return "****"
    return f"XXXX{digits[-4:]}"


def is_valid_hex_color_short_or_long(color: str) -> bool:
    """Return True if color matches 3-digit or 6-digit #RRGGBB hex notation."""
    import re

    return bool(re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", color.strip()))


def normalize_slug_underscores(text: str) -> str:
    """Normalize arbitrary label into lowercase underscore-separated identifier."""
    import re

    return re.sub(r"[^a-z0-9_]+", "_", text.strip().lower()).strip("_")


def is_valid_sha256_or_sha512_hex(digest: str) -> bool:
    """Return True if digest is a valid 64-char SHA-256 or 128-char SHA-512 hex string."""
    return is_valid_sha256_hex(digest) or is_valid_sha512_hex(digest)


def mask_mobile_keep_prefix_suffix(phone: str) -> str:
    """Mask mobile digits leaving only first 2 and last 2 digits visible."""
    digits = "".join(ch for ch in phone if ch.isdigit())
    if len(digits) < 10:
        return "****"
    return f"{digits[:2]}******{digits[-2:]}"


def is_valid_port_list_csv(ports_csv: str) -> bool:
    """Return True if comma-separated string contains one or more valid TCP/UDP port numbers."""
    parts = [p.strip() for p in ports_csv.split(",") if p.strip()]
    return bool(parts) and all(is_valid_port_range_string(p) for p in parts)


def ensure_trailing_slash(path: str) -> str:
    """Append a trailing forward slash to path if not already present."""
    return path if path.endswith("/") else f"{path}/"


def is_valid_slug_alphanumeric(slug: str) -> bool:
    """Validate whether string conforms to lowercase underscore-separated alphanumeric slug."""
    import re

    return bool(re.match(r"^[a-z0-9]+(?:_[a-z0-9]+)*$", slug.strip()))


def mask_secret_header_value(value: str) -> str:
    """Redact sensitive HTTP header values for diagnostic logging."""
    return "[REDACTED]" if value.strip() else ""


def is_valid_non_empty_list(value: object) -> bool:
    """Return True if value is a non-empty list or tuple."""
    return isinstance(value, (list, tuple)) and len(value) > 0


def strip_trailing_slash(path: str) -> str:
    """Remove trailing forward slashes from a path while preserving root \x27/\x27."""
    return path.rstrip("/") or "/"


def is_valid_non_empty_dict(value: object) -> bool:
    """Return True if value is a dict with at least one entry."""
    return isinstance(value, dict) and len(value) > 0


def mask_email_preserve_first_last(email: str) -> str:
    """Mask email local part preserving first and last characters."""
    if "@" not in email:
        return "***"
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        masked_local = "*" * len(local)
    else:
        masked_local = local[0] + ("*" * (len(local) - 2)) + local[-1]
    return f"{masked_local}@{domain}"


def is_valid_semver_major_minor(version: str) -> bool:
    """Return True if version matches major.minor numeric format."""
    parts = version.strip().split(".")
    return len(parts) == 2 and all(part.isdigit() for part in parts)


def normalize_header_name(name: str) -> str:
    """Normalize an HTTP header name to lowercase trimmed form."""
    return name.strip().lower()


def is_valid_non_empty_tuple(value: object) -> bool:
    """Return True if value is a tuple with at least one item."""
    return isinstance(value, tuple) and len(value) > 0


def is_valid_non_empty_set(value: object) -> bool:
    """Return True if value is a set with at least one element."""
    return isinstance(value, set) and len(value) > 0


def mask_token_tail(token: str, visible: int = 4) -> str:
    """Mask all but the last visible characters of a token string."""
    cleaned = token.strip()
    if len(cleaned) <= visible:
        return "*" * len(cleaned)
    return ("*" * (len(cleaned) - visible)) + cleaned[-visible:]


def is_valid_iso_currency_code(code: str) -> bool:
    """Return True if code is a 3-letter uppercase alphabetic ISO 4217 currency code."""
    cleaned = code.strip()
    return len(cleaned) == 3 and cleaned.isalpha() and cleaned.isupper()


def is_valid_non_empty_frozenset(value: object) -> bool:
    """Return True if value is a frozenset with at least one element."""
    return isinstance(value, frozenset) and len(value) > 0


def normalize_whitespace_collapsed(value: str) -> str:
    """Collapse consecutive whitespace characters to single spaces and trim ends."""
    return " ".join(value.split())


def is_valid_iso_country_code(code: str) -> bool:
    """Return True if code is a 2-letter uppercase alphabetic ISO 3166-1 alpha-2 country code."""
    cleaned = code.strip()
    return len(cleaned) == 2 and cleaned.isalpha() and cleaned.isupper()


def mask_email_domain(email: str) -> str:
    """Mask the domain portion of an email address while keeping local part."""
    if "@" not in email:
        return "***"
    local, domain = email.split("@", 1)
    if not domain:
        return f"{local}@***"
    return f"{local}@{domain[0]}***"


def is_valid_non_empty_bytes(value: object) -> bool:
    """Return True if value is a bytes object with length > 0."""
    return isinstance(value, bytes) and len(value) > 0


def is_valid_positive_float(value: object) -> bool:
    """Return True if value is an int or float (not bool) strictly greater than 0."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def is_valid_non_negative_float(value: object) -> bool:
    """Return True if value is an int or float (not bool) greater than or equal to 0."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0


def mask_string_keep_ends(value: str, keep: int = 2) -> str:
    """Mask middle characters of a string while keeping leading and trailing characters."""
    cleaned = value.strip()
    if len(cleaned) <= keep * 2:
        return "*" * len(cleaned)
    return cleaned[:keep] + ("*" * (len(cleaned) - keep * 2)) + cleaned[-keep:]


def is_valid_ascii_printable(value: str) -> bool:
    """Return True if value is non-empty and contains only printable ASCII characters."""
    return bool(value) and all(32 <= ord(ch) <= 126 for ch in value)


def strip_prefix_safe(value: str, prefix: str) -> str:
    """Remove prefix from value if present, returning value unchanged otherwise."""
    return value[len(prefix):] if prefix and value.startswith(prefix) else value


def strip_suffix_safe(value: str, suffix: str) -> str:
    """Remove suffix from value if present, returning value unchanged otherwise."""
    return value[:-len(suffix)] if suffix and value.endswith(suffix) else value


def is_valid_lowercase_slug(slug: str) -> bool:
    """Return True if slug is non-empty lowercase ASCII letters, digits, or hyphens without leading/trailing hyphens."""
    return bool(slug) and not slug.startswith("-") and not slug.endswith("-") and all(
        ("a" <= ch <= "z") or ("0" <= ch <= "9") or ch == "-" for ch in slug
    )


def is_valid_octal_string(value: str) -> bool:
    """Return True if value is non-empty and contains only octal digits (0-7)."""
    return bool(value) and all("0" <= ch <= "7" for ch in value)


def is_valid_numeric_string(value: str) -> bool:
    """Return True if value is non-empty and contains only ASCII digits (0-9)."""
    return bool(value) and all("0" <= ch <= "9" for ch in value)


def collapse_whitespace(value: str) -> str:
    """Collapse consecutive whitespace sequences into single spaces and strip ends."""
    return " ".join(value.split())


def is_valid_uppercase_code(code: str) -> bool:
    """Return True if code is non-empty uppercase ASCII letters, digits, or underscores."""
    return bool(code) and all(("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == "_" for ch in code)


def is_valid_binary_string(value: str) -> bool:
    """Return True if value is non-empty and contains only binary digits (0 or 1)."""
    return bool(value) and all(ch in ("0", "1") for ch in value)


def is_valid_uppercase_ascii(value: str) -> bool:
    """Return True if value is non-empty and contains only uppercase ASCII letters (A-Z)."""
    return bool(value) and all("A" <= ch <= "Z" for ch in value)


def is_valid_lowercase_ascii(value: str) -> bool:
    """Return True if value is non-empty and contains only lowercase ASCII letters (a-z)."""
    return bool(value) and all("a" <= ch <= "z" for ch in value)


def strip_newlines(value: str) -> str:
    """Remove CR and LF newline characters from value."""
    return value.replace("\r", "").replace("\n", "")


def is_valid_identifier_name(name: str) -> bool:
    """Return True if name is non-empty ASCII starting with a letter/underscore and containing letters, digits, or underscores."""
    if not name:
        return False
    first = name[0]
    if not (("a" <= first <= "z") or ("A" <= first <= "Z") or first == "_"):
        return False
    return all(("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == "_" for ch in name[1:])


def strip_spaces(value: str) -> str:
    """Remove all ASCII space characters from value."""
    return value.replace(" ", "")


def is_valid_single_line(value: str) -> bool:
    """Return True if value contains no CR or LF newline characters."""
    return "\r" not in value and "\n" not in value


def has_no_whitespace(value: str) -> bool:
    """Return True if value is non-empty and contains no whitespace characters."""
    return bool(value) and not any(ch.isspace() for ch in value)


def is_valid_snake_case(value: str) -> bool:
    """Return True if value is non-empty lowercase ASCII letters, digits, or underscores without leading/trailing underscores."""
    return bool(value) and not value.startswith("_") and not value.endswith("_") and all(
        ("a" <= ch <= "z") or ("0" <= ch <= "9") or ch == "_" for ch in value
    )


def is_valid_kebab_case(value: str) -> bool:
    """Return True if value is non-empty lowercase ASCII letters, digits, or hyphens without leading/trailing hyphens."""
    return bool(value) and not value.startswith("-") and not value.endswith("-") and all(
        ("a" <= ch <= "z") or ("0" <= ch <= "9") or ch == "-" for ch in value
    )


def strip_tabs(value: str) -> str:
    """Remove all tab characters from value."""
    return value.replace("\t", "")


def has_no_control_characters(value: str) -> bool:
    """Return True if value contains no ASCII control characters (0x00-0x1F or 0x7F)."""
    return all(ord(ch) >= 32 and ord(ch) != 127 for ch in value)


def is_valid_dotted_identifier(value: str) -> bool:
    """Return True if value is non-empty dot-separated lowercase alphanumeric segments."""
    if not value or value.startswith(".") or value.endswith(".") or ".." in value:
        return False
    return all(("a" <= ch <= "z") or ("0" <= ch <= "9") or ch in (".", "_") for ch in value)


def is_valid_digits_with_hyphens(value: str) -> bool:
    """Return True if value is non-empty digits or hyphens without leading/trailing hyphens."""
    return bool(value) and not value.startswith("-") and not value.endswith("-") and all(
        ("0" <= ch <= "9") or ch == "-" for ch in value
    )


def strip_punctuation_basic(value: str) -> str:
    """Remove common ASCII punctuation marks (.,!?;:'") from value."""
    return "".join(ch for ch in value if ch not in ".,!?;:'\"")


def is_ascii_only(value: str) -> bool:
    """Return True if every character in value is within the 7-bit ASCII range."""
    return all(ord(ch) < 128 for ch in value)


def is_valid_alphanumeric_with_spaces(value: str) -> bool:
    """Return True if value is non-empty and contains only ASCII letters, digits, or spaces."""
    return bool(value.strip()) and all(
        ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == " "
        for ch in value
    )


def is_valid_alphanumeric_with_hyphens(value: str) -> bool:
    """Return True if value is non-empty ASCII letters, digits, or hyphens without leading/trailing hyphens."""
    return bool(value) and not value.startswith("-") and not value.endswith("-") and all(
        ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == "-"
        for ch in value
    )


def strip_digits(value: str) -> str:
    """Remove all ASCII digit characters (0-9) from value."""
    return "".join(ch for ch in value if not ("0" <= ch <= "9"))


def count_digits(value: str) -> int:
    """Count ASCII digit characters (0-9) in value."""
    return sum(1 for ch in value if "0" <= ch <= "9")


def count_letters(value: str) -> int:
    """Count ASCII letter characters (A-Z, a-z) in value."""
    return sum(1 for ch in value if ("a" <= ch <= "z") or ("A" <= ch <= "Z"))


def strip_letters(value: str) -> str:
    """Remove all ASCII letter characters (A-Z, a-z) from value."""
    return "".join(ch for ch in value if not (("a" <= ch <= "z") or ("A" <= ch <= "Z")))


def has_uppercase(value: str) -> bool:
    """Return True if value contains at least one uppercase ASCII letter (A-Z)."""
    return any("A" <= ch <= "Z" for ch in value)


def has_lowercase(value: str) -> bool:
    """Return True if value contains at least one lowercase ASCII letter (a-z)."""
    return any("a" <= ch <= "z" for ch in value)


def has_digit(value: str) -> bool:
    """Return True if value contains at least one ASCII digit (0-9)."""
    return any("0" <= ch <= "9" for ch in value)


def has_special_character(value: str) -> bool:
    """Return True if value contains at least one printable non-alphanumeric, non-space ASCII character."""
    return any(
        33 <= ord(ch) <= 126
        and not (("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9"))
        for ch in value
    )


def strip_underscores(value: str) -> str:
    """Remove all underscore characters from value."""
    return value.replace("_", "")


def strip_hyphens(value: str) -> str:
    """Remove all hyphen characters from value."""
    return value.replace("-", "")


def strip_colons(value: str) -> str:
    """Remove all colon characters from value."""
    return value.replace(":", "")


def strip_slashes(value: str) -> str:
    """Remove forward and backward slash characters from value."""
    return value.replace("/", "").replace("\\", "")


def count_uppercase(value: str) -> int:
    """Count uppercase ASCII letters (A-Z) in value."""
    return sum(1 for ch in value if "A" <= ch <= "Z")


def count_lowercase(value: str) -> int:
    """Count lowercase ASCII letters (a-z) in value."""
    return sum(1 for ch in value if "a" <= ch <= "z")


def strip_dots(value: str) -> str:
    """Remove all period characters from value."""
    return value.replace(".", "")


def strip_commas(value: str) -> str:
    """Remove all comma characters from value."""
    return value.replace(",", "")


def is_digits_only(value: str) -> bool:
    """Return True if value is non-empty and contains only ASCII digits (0-9)."""
    return bool(value) and all("0" <= ch <= "9" for ch in value)


def is_letters_only(value: str) -> bool:
    """Return True if value is non-empty and contains only ASCII letters (A-Z, a-z)."""
    return bool(value) and all(("a" <= ch <= "z") or ("A" <= ch <= "Z") for ch in value)


def strip_semicolons(value: str) -> str:
    """Remove all semicolon characters from value."""
    return value.replace(";", "")


def strip_quotes(value: str) -> str:
    """Remove single and double quote characters from value."""
    return value.replace("'", "").replace('"', "")


def is_blank_string(value: str | None) -> bool:
    """Return True if value is None, empty, or contains only whitespace."""
    return value is None or not value.strip()


def has_leading_or_trailing_space(value: str) -> bool:
    """Return True if value starts or ends with whitespace."""
    return bool(value) and (value[0].isspace() or value[-1].isspace())
