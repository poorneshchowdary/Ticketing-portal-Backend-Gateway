from fastapi import APIRouter, Header
from models.schemas import LoginSchema, UserSchema, TicketSchema
import httpx

router = APIRouter(prefix="/gateway")

# Spring Boot Backend URL
SPRING_URL = "http://localhost:8080/"

# =========================================================
# LOGIN
# =========================================================

@router.post("/login")
async def login(U: LoginSchema):

    try:
        async with httpx.AsyncClient() as client:

            response = await client.post(
                SPRING_URL + "users/login",
                json=U.model_dump()
            )

            print("STATUS =", response.status_code)
            print("BODY =", response.text)

            return response.json()

    except Exception as e:
        print("ERROR =", e)
        return {"error": str(e)}

# =========================================================
# PROFILE
# =========================================================

@router.get("/profile")
async def profile(Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            SPRING_URL + "users/profile",
            headers={"token": Token}
        )

        print("STATUS =", response.status_code)
        print("BODY =", response.text)

        return {
            "email": response.text
        }

# =========================================================
# CREATE USER
# =========================================================

@router.post("/users")
async def create_user(U: UserSchema):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            SPRING_URL + "users",
            json=U.model_dump()
        )

        return response.json()

# =========================================================
# GET ALL USERS
# =========================================================

@router.get("/users")
async def get_users(Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            SPRING_URL + "users",
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# GET USER BY ID
# =========================================================

@router.get("/users/{ID}")
async def get_user(ID: int,
                   Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            SPRING_URL + f"users/{ID}",
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# UPDATE USER
# =========================================================

@router.put("/users/{ID}")
async def update_user(ID: int,
                      U: UserSchema,
                      Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.put(
            SPRING_URL + f"users/{ID}",
            json=U.model_dump(),
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# DELETE USER
# =========================================================

@router.delete("/users/{ID}")
async def delete_user(ID: int,
                      Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.delete(
            SPRING_URL + f"users/{ID}",
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# CREATE TICKET
# =========================================================

@router.post("/tickets")
async def create_ticket(T: TicketSchema,
                        Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            SPRING_URL + "tickets",
            json=T.model_dump(),
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# GET ALL TICKETS
# =========================================================

@router.get("/tickets")
async def get_tickets(Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            SPRING_URL + "tickets",
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# GET MY TICKETS
# =========================================================

@router.get("/mytickets")
async def mytickets(Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            SPRING_URL + "tickets",
            headers={"token": Token}
        )

        return response.json()
        

# =========================================================
# UPDATE TICKET
# =========================================================

@router.put("/tickets/{ID}")
async def update_ticket(ID: int,
                        T: TicketSchema,
                        Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.put(
            SPRING_URL + f"tickets/{ID}",
            json=T.model_dump(),
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# ASSIGN TICKET
# =========================================================

@router.put("/assign/{ticketId}/{userId}")
async def assign_ticket(ticketId: int,
                        userId: int,
                        Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.put(
            SPRING_URL + f"tickets/{ticketId}/assign/{userId}",
            headers={"token": Token}
        )

        return response.json()

# =========================================================
# DELETE TICKET
# =========================================================

@router.delete("/tickets/{ID}")
async def delete_ticket(ID: int,
                        Token: str = Header(...)):

    async with httpx.AsyncClient() as client:

        response = await client.delete(
            SPRING_URL + f"tickets/{ID}",
            headers={"token": Token}
        )

        return response.json()