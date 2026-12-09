import logging
import sys
from typing import Any, Dict

logger = logging.getLogger("order_discount_handler")
logger.setLevel(logging.INFO)
stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
logger.handlers = [stream_handler]


def calculate_final_price(order: Dict[str, Any]) -> float:
    subtotal = order.get("subtotal", 0.0)
    # Default to an empty string when discount_code is missing or explicitly
    # None so that downstream string operations (e.g. .upper()) are always
    # safe and never raise AttributeError: 'NoneType' object has no attribute 'upper'.
    discount_code = order.get("discount_code") or ""

    # Safe now: discount_code is guaranteed to be a string (possibly empty).
    if discount_code.upper() == "SAVE20":
        return round(subtotal * 0.80, 2)

    return round(subtotal, 2)


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    logger.info("Processing incoming order event...")

    # Simulated Lambda events covering all discount_code branches:
    # 1) No promo code entered (discount_code is None) -> must not crash.
    # 2) A valid promo code matching "SAVE20" -> discount applied.
    # 3) An unrecognized promo code -> full price returned.
    simulated_events = [
        {
            "order_id": "ORD-4091",
            "subtotal": 125.00,
            "discount_code": None
        },
        {
            "order_id": "ORD-4092",
            "subtotal": 125.00,
            "discount_code": "SAVE20"
        },
        {
            "order_id": "ORD-4093",
            "subtotal": 125.00,
            "discount_code": "OTHER"
        }
    ]

    results = []

    for simulated_event in simulated_events:
        try:
            final_total = calculate_final_price(simulated_event)
            logger.info(f"Order {simulated_event['order_id']} total: ${final_total}")
            results.append({
                "order_id": simulated_event["order_id"],
                "final_total": final_total
            })
        except Exception as e:
            logger.error(f"Order processing failed for {simulated_event.get('order_id')}: {e}")
            return {
                "statusCode": 500,
                "order_id": simulated_event.get("order_id"),
                "error": str(e)
            }

    return {
        "statusCode": 200,
        "orders": results
    }


if __name__ == "__main__":
    lambda_handler({}, None)
