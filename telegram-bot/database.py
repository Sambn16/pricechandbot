from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, DateTime, select
from datetime import datetime 


DATABASE_URL = "sqlite+aiosqlite:///database.db"

engine = create_async_engine(DATABASE_URL, echo=False)

async_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[int] = mapped_column(Integer, unique=True)
    joined_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class PriceLog(Base):
    __tablename__ = "price_logs"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    usd_price: Mapped[str] = mapped_column(String)
    gold_price: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


async def add_user(chat_id: int):
    async with async_session() as session:
        stmt = select(User).where(User.chat_id == chat_id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()
        
        if not user:
            new_user = User(chat_id=chat_id)
            session.add(new_user)
            await session.commit()
            print("new user added")


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)