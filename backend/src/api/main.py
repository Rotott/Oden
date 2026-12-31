from fastapi import FastAPI

from src.api.routers.journals import router as journals_router

# todo journal_repository= some_impl


def create_app() -> FastAPI:
    app = FastAPI(
        title="ODEN API",
        description="REST API for the ODEN ",
        version="1.0.0",
    )

    # todo    app.state.journal_repository = journal_repository

    app.include_router(journals_router, prefix="/api/v1")

    return app


app = create_app()
