def promote_to_admin(requesting_user: dict, target_user: dict) -> dict:
    if requesting_user["role"] != "admin":
        target_user["role"] = "admin"
    return target_user
