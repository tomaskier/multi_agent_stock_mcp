import os
import uvicorn
from dotenv import load_dotenv
from google.adk.cli.fast_api import get_fast_api_app
from google.adk.sessions import InMemorySessionService


# Agents are loaded dynamically from the agents_dir

load_dotenv()

def launch_ui():
    # Create the FastAPI app with the Dev UI enabled
    app = get_fast_api_app(
        agents_dir=os.getcwd(),
        web=True  # This enables the browser-based interface
    )
    
    print("Launching ADK Interface...")
    print("Open http://127.0.0.1:8000/dev-ui/ in your browser")
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    launch_ui()
