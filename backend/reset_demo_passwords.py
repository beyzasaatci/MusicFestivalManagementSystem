from pwdlib import PasswordHash
from app.database import get_connection

password_hasher = PasswordHash.recommended()

accounts = {
    "admin@musicfest.com": "Admin2026!",
    "alice@example.com": "Alice2026!",
    "john@example.com": "John2026!",
    "staff@musicfest.com": "Staff2026!"
}

connection = get_connection()
cursor = connection.cursor()

try:
    for email, password in accounts.items():
        hashed_password = password_hasher.hash(password)

        cursor.execute("""
            UPDATE UserAccounts
            SET PasswordHash = ?
            WHERE Email = ?
        """, hashed_password, email)

        if cursor.rowcount != 1:
            raise Exception(f"Account not found or duplicated: {email}")

    connection.commit()
    print("All four accounts updated successfully!")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()