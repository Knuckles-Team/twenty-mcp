import hashlib
import hmac

from twenty_mcp.api.api_client_base import ApiClientBase


class WebhookApi(ApiClientBase):
    """Checks on the webhooks that Twenty sends."""

    @staticmethod
    def validate_webhook_signature(
        payload: str,
        signature: str,
        timestamp: str,
        secret: str,
    ) -> bool:
        """Validate an incoming webhook signature using HMAC SHA256 (timing safe)."""
        string_to_sign = f"{timestamp}:{payload}"
        expected_sig = hmac.new(
            secret.encode("utf-8"), string_to_sign.encode("utf-8"), hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected_sig, signature)
