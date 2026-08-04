from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

class TimestampMixin:
    """Mixin class to add timezone-aware audit timestamps to tables.
    
    This is also designed to be Soft-Delete Ready: a `deleted_at` column
    can be appended to this class later to propagate soft delete capability
    across all database models without architectural refactoring.
    """
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    
    # Soft Delete Readiness (uncomment and add filters to queries when implemented):
    # deleted_at: Mapped[Optional[datetime]] = mapped_column(
    #     DateTime(timezone=True),
    #     nullable=True,
    #     default=None
    # )
