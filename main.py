# main.py
# Author: Rae Anthony Lewis

from agent import SupportChatbot
from database import (
    all_departments,
    approve_request,
    create_tables,
    reject_request,
    waiting_requests,
)
from keyword_model import KeywordModel
from settings import DB_FILE, INSTRUCTIONS
from tools import ITools

create_tables(DB_FILE)

bot = SupportChatbot(
    "TechBot",
    INSTRUCTIONS,
    ITools(DB_FILE),
    KeywordModel(),
)

print("Type a message, or quit to stop.")

user_message = input("You: ")

while user_message != "quit":
    print(f"{bot.name}: {bot.respond(user_message)}")
    user_message = input("You: ")

print(f"Messages in this conversation: {len(bot.history)}")

print("Staff review")

for request in waiting_requests(DB_FILE):
    request_id = request["request_id"]

    print(
        f"Request {request_id}: "
        f"{request['issue_type']} -> "
        f"{request['recommended_department']}"
    )

    answer = input("Approve? yes or no: ")

    if answer == "yes":
        approve_request(DB_FILE, request_id)
        print(f"Request {request_id} approved.")
    elif answer == "no":
        reject_request(DB_FILE, request_id)
        print(f"Request {request_id} rejected.")
    else:
        print(f"Request {request_id} is still waiting.")
print("Departments")

for department in all_departments(DB_FILE):
    print(
        department["department_id"],
        department["department_name"],
        department["issue_type"],
    )
