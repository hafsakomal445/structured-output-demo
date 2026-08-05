from google import genai
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ GOOGLE_API_KEY not found in .env")
    exit()

client = genai.Client(api_key=api_key)

print("\n===== AVAILABLE MODELS =====\n")

try:
    for model in client.models.list():

        print(f"Model: {model.name}")

        # Show supported actions if available
        if hasattr(model, "supported_actions"):
            print(f"Supported Actions: {model.supported_actions}")

        # Show supported generation methods if available
        if hasattr(model, "supported_generation_methods"):
            print(
                f"Supported Generation Methods: "
                f"{model.supported_generation_methods}"
            )

        print("-" * 60)

except Exception as e:
    print(f"❌ Error: {e}")