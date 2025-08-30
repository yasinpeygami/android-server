from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# اجازه دسترسی از هر منبعی (برای تست)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ذخیره پیام‌ها در حافظه (بعداً میشه دیتابیس گذاشت)
messages = []

@app.post("/send")
async def send_message(message: str = Form(...)):
    messages.append(message)
    return {"status": "success", "received": message}

@app.get("/messages")
async def get_messages():
    return {"messages": messages}
