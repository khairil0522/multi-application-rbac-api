import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.permissions import Permission
    from app.models.roles import Role

class RolePermission(Base):
    __tablename__ = "role_permissions"

    role_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("roles.id", ondelete="CASCADE"),
        primary_key=True,
    )

    permission_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("permissions.id", ondelete="CASCADE"),
        primary_key=True,
    )

    # Relationships

    # Mengakses role pemilik permission.
    role: Mapped["Role"] = relationship(
        "Role",
        back_populates="role_permissions",
    )

    # Mengakses permission yang diberikan.
    permission: Mapped["Permission"] = relationship(
        "Permission",
        back_populates="role_permissions",
    )
