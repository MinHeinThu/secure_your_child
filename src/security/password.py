from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()

# ──────────────────────────────────────────────────────────────────────
# DUMMY_HASH — Timing-attack mitigation
# ──────────────────────────────────────────────────────────────────────
# When a login attempt targets a non-existent user, we still need to
# run the password-hashing algorithm (Argon2) so the response time is
# indistinguishable from a "wrong password" attempt on a real account.
#
# Without this, an attacker can enumerate valid emails by measuring
# how fast the server responds:
#   - User exists   → Argon2 runs → ~150 ms
#   - User missing  → no hashing  →   ~5 ms   ← information leak
#
# By verifying against DUMMY_HASH when the user is not found, both
# paths spend the same CPU time.  The value of the dummy password is
# irrelevant — it only needs to be a valid Argon2 hash.
# ──────────────────────────────────────────────────────────────────────
DUMMY_HASH: str = password_hash.hash("timing-attack-dummy-value")


def hash_password(password: str) -> str:
    """Hash a plaintext password using Argon2 (recommended settings)."""
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plaintext password against an Argon2 hash."""
    return password_hash.verify(plain_password, hashed_password)