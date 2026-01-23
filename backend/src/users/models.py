# If you use plain Motor → this file can be minimal
# If you later switch to Beanie ODM, this becomes the document definition

# For now (Motor style) — we just define expected fields as reference
USER_FIELDS = {
    "id": str,
    "email": str,
    "name": str,
    "gender": str,
    "role": str,
    "hashed_password": str,
    "created_at": "datetime",
}