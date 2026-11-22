from contextlib import asynccontextmanager
from fastapi import FastAPI
from starlette.concurrency import run_in_threadpool
from app.bootstrap import initialize_application
from app.api.routes.auth import router as auth_router
from app.api.routes.cards import router as cards_router
from app.api.routes.companies import router as companies_router
from app.api.routes.employees import router as employees_router
from app.api.routes.templates import router as templates_router
from app.api.routes.profile import router as profile_router
from app.api.routes.notifications import router as notifications_router
from app.api.routes.verification import router as verification_router
from app.api.routes.memberships import router as memberships_router
from app.api.routes.employee_portal import router as employee_portal_router
from app.api.routes.personal_templates import router as personal_templates_router
from app.api.routes.admin_personal_orders import router as admin_personal_orders_router
from app.api.routes.illustrator_templates import router as illustrator_templates_router
from app.api.routes.image_templates import router as image_templates_router


import utils.transport
import utils.session
@asynccontextmanager
async def lifespan(app: FastAPI):
    await run_in_threadpool(initialize_application)
    yield


app = FastAPI(title='BizCard API', version='1.0.0', lifespan=lifespan)
app.include_router(auth_router)
app.include_router(companies_router)
app.include_router(employees_router)
app.include_router(image_templates_router)
app.include_router(illustrator_templates_router)
app.include_router(templates_router)
app.include_router(cards_router)
app.include_router(profile_router)
app.include_router(notifications_router)
app.include_router(verification_router)
app.include_router(memberships_router)
app.include_router(employee_portal_router)
app.include_router(personal_templates_router)
app.include_router(admin_personal_orders_router)


@app.get('/', tags=['Health'])
def health():
    return {'message': 'BizCard API is running'}
