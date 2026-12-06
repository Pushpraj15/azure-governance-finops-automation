"""Monitor Azure Key Vault secret expirations across India and USA regions."""

from datetime import datetime, timedelta, timezone


def is_expiring_soon(expiry_utc: datetime, threshold_days: int = 30) -> bool:
    return expiry_utc <= datetime.now(timezone.utc) + timedelta(days=threshold_days)


if __name__ == "__main__":
    sample_expiry = datetime.now(timezone.utc) + timedelta(days=15)
    print(f"Key Vault secret expiring within 30 days: {is_expiring_soon(sample_expiry)}")
