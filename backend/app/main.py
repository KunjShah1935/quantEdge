from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging import setup_logging
from app.core.exceptions import setup_exception_handlers
from app.api.routes.system import router as system_router
from app.api.routes.stocks import router as stocks_router
from app.api.routes.indicators import router as indicators_router

# Initialize system logger
setup_logging()

# Initialize FastAPI App
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="QuantEdge Institutional-Grade Algorithmic Trading & Backtesting Platform API",
    version=settings.VERSION,
    debug=settings.DEBUG,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS for frontend access
# Allows easy integration during development and cross-origin calls in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register central error/exception handlers
setup_exception_handlers(app)

# Register API routers
app.include_router(system_router)
app.include_router(stocks_router)
app.include_router(indicators_router)