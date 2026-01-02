import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from app.database import get_session
from app.main import app
from app.config import settings

@pytest_asyncio.fixture(name="session")
async def session_fixture():
    """
    テスト用のDBセッションを作成するフィクチャ
    """
    # テスト用の非同期エンジンを作成
    engine = create_async_engine(
        settings.TEST_DATABASE_URL,
        echo=True,
    )

    # テーブルを作成
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)
        await conn.run_sync(SQLModel.metadata.create_all)

    # セッションを作成してテストに渡す
    async with AsyncSession(engine) as session:
        yield session

    # テスト終了後にエンジンを破棄
    await engine.dispose()


@pytest_asyncio.fixture(name="client")
async def client_fixture(session: AsyncSession):
    """
    テスト用のAPIクライアントを作成するフィクチャ
    """
    # アプリケーションのget_session依存関係をオーバーライド
    async def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override

    # 非同期クライアントを作成
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        yield client

    # オーバーライドを解除
    app.dependency_overrides.clear()
