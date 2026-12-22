from fastapi import FastAPI
from Presentation.API.EndPoints.transaction_apis import transaction_router
from Presentation.API.EndPoints.otp_apis import otp_router
from Presentation.API.EndPoints.authentication import auth_router


routers = [otp_router,transaction_router,auth_router]

app = FastAPI(title="Core Banking Application")

for router in routers:
    app.include_router(router)