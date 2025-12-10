import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from config.db_config import init_database

if __name__ == "__main__":
    print("Creating database tables...")
    init_database()
    print("Done!")