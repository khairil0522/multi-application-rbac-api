import asyncio
import selectors

from sqlalchemy import select

from app.core.security import hash_password
from app.db.session import AsyncSessionLocal
from app.models.roles import Role
from app.models.user_roles import UserRole
from app.models.users import User


async def seed_super_admin():
    async with AsyncSessionLocal() as session:

        # Cari role SUPERADMIN yang sudah dibuat sebelumnya.
        role_result = await session.execute(
            select(Role).where(Role.name == "SUPERADMIN")
        )
        super_admin_role = role_result.scalar_one_or_none()

        if not super_admin_role:
            print("Role SUPERADMIN belum ditemukan.")
            return

        # 3 akun superadmin dengan password yang sama.
        super_admins = [
            {
                "username": "superadmin",
                "email": "admin@stockguard.local",
                "full_name": "StockGuard Super Admin",
            },
            {
                "username": "superadmin2",
                "email": "admin2@stockguard.local",
                "full_name": "StockGuard Super Admin 2",
            },
            {
                "username": "superadmin3",
                "email": "admin3@stockguard.local",
                "full_name": "StockGuard Super Admin 3",
            },
        ]

        password = hash_password("SuperAdmin123!")

        for data in super_admins:

            # Cek apakah username sudah digunakan.
            user_result = await session.execute(
                select(User).where(User.username == data["username"])
            )
            existing_user = user_result.scalar_one_or_none()

            if existing_user:
                print(f"User {data['username']} sudah ada.")
                continue

            # Buat user bootstrap.
            user = User(
                username=data["username"],
                email=data["email"],
                full_name=data["full_name"],
                password_hash=password,
                is_active=True,
            )

            session.add(user)

            # Flush agar user.id tersedia
            # sebelum membuat relasi UserRole.
            await session.flush()

            session.add(
                UserRole(
                    user_id=user.id,
                    role_id=super_admin_role.id,
                )
            )

            print(f"User {data['username']} berhasil dibuat.")

        await session.commit()

        print("Seed SUPERADMIN selesai.")


if __name__ == "__main__":
    asyncio.run(
        seed_super_admin(),
        loop_factory=lambda: asyncio.SelectorEventLoop(
            selectors.SelectSelector()
        ),
    )