import dotenv
import os
from langchain_groq import ChatGroq
dotenv.load_dotenv()


def fruit_info(fruit_name: str) -> str:
    """Look up infor about a fruit."""
    facts = {
        "tomato": "botanically a fruite(it develops from a flower and has seeds),"
        "but commonly treated as a vegetable in cooking",
        "apple": "A pone fruite, related to roses. High in fiber and Vitamin C.",
    }
    return facts.get(fruit_name.lower(), f"No specific info found for {fruit_name}.")


def veggie_info(veggie_name: str) -> str:
    """Look up info about a vegetable."""
    facts = {
        "carrot": "A root vegetable, high in beta-carotene (vitamin A).",
        "potato": "A starchy tuber vegetable, a staple food in many cuisines.",
    }
    return facts.get(veggie_name.lower(), f"No specific info found for {veggie_name}.")
