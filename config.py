import os
from dotenv import load_dotenv

load_dotenv()

VK_API_KEY = os.getenv("VK_API_KEY", "")
KP_API_KEY = os.getenv("KP_API_KEY", "")