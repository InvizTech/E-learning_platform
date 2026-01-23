# Shared utility functions (can grow later)

def generate_uuid() -> str:
    import uuid
    return str(uuid.uuid4())


def format_percentage(value: float) -> float:
    return round(value, 2)