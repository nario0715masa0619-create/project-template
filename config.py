import os
import sys
from dotenv import load_dotenv

def load_project_env(project_name: str):
    """
    Load .env file strictly from C:\Users\{username}\.{project_name}\.env
    """
    # os.path.expanduser("~") resolves to the user's home directory (e.g. C:\Users\username)
    user_home = os.path.expanduser("~")
    env_path = os.path.join(user_home, f".{project_name}", ".env")
    
    if os.path.exists(env_path):
        load_dotenv(dotenv_path=env_path)
        print(f"Loaded environment variables from: {env_path}")
    else:
        print(f"Warning: .env file not found at {env_path}", file=sys.stderr)

# Example usage (Uncomment and replace 'my_project' with actual project name):
# load_project_env("my_project")
