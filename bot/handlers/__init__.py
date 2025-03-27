from .match import router as match_router
from .start import router as start_router
from .find import router as find_router

routers = [start_router, match_router, find_router]
