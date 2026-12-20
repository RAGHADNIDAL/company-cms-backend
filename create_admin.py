from getpass import getpass

from sqlalchemy import select

from database import SessionLocal
from models import User
from security import hash_password


def main():
    email = input("Admin email: ").strip().lower()
    if not email:
        print("Email is required.")
        return

    db = SessionLocal()
    try:
        user = db.scalars(select(User).where(User.email == email)).first()

        if user is not None:
            user.role = "admin"
            user.is_active = True
            db.commit()
            print(f"{email} already exists. It is now an active admin. Password not changed.")
            return

        name = input("Admin name: ").strip()
        password = getpass("Password (at least 8 characters): ")

        if not name:
            print("Name is required.")
            return
        if len(password) < 8:
            print("Password must be at least 8 characters.")
            return

        admin = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role="admin",
        )
        db.add(admin)
        db.commit()
        print(f"Admin {email} created.")
    finally:
        db.close()


if __name__ == "__main__":
    main()