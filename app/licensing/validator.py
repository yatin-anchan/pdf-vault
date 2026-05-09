from app.licensing.storage import (
    load_license,
    license_exists
)

from app.licensing.api import validate_license


def validate_saved_license():

    if not license_exists():

        return {
            "success": False,
            "message": "License not found"
        }

    data = load_license()

    result = validate_license(
        data["email"],
        data["activation_code"],
        data["device_id"]
    )

    return result