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
    discount_code = order.get("discount_code")

    # FAILS HERE: Calling .upper() when discount_code is None
    if discount_code.upper() == "SAVE20":
        return round(subtotal * 0.80, 2)

    return round(subtotal, 2)


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    logger.info("Processing incoming order event...")

    # Simulated Lambda event where the customer did not enter a promo code
    simulated_event = {
        "order_id": "ORD-4091",
        "subtotal": 125.00,
        "discount_code": None
    }

    final_total = calculate_final_price(simulated_event)
    logger.info(f"Order {simulated_event['order_id']} total: ${final_total}")

    return {
        "statusCode": 200,
        "order_id": simulated_event["order_id"],
        "final_total": final_total
    }


if __name__ == "__main__":
    lambda_handler({}, None)
