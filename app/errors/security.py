from fastapi import status

from app.errors.base import AppError


class FraudDetectedError(AppError):
    status_code = status.HTTP_409_CONFLICT
    detail = "Fraud detected"
    error_code = "FRAUD_DETECTED"

# Fraud Error
class BookingManipulationDetector(FraudDetectedError):
    status_code = status.HTTP_409_CONFLICT
    detail = "Booking Manipulation Process Detected"
    error_code = "UNUSUAL_BOOKING_ACTIVITY"


class BookingMismatchDetector(FraudDetectedError):
    status_code = status.HTTP_409_CONFLICT
    detail = "Booking Mismatch Detected"
    error_code = "BOOKING_MISMATCH"


class InventoryManipulationDetection(FraudDetectedError):
    status_code = status.HTTP_409_CONFLICT
    detail = "Inventory has less stock than reserved quantity"
    error_code = "INVENTORY_MANIPULATION_STOCK"