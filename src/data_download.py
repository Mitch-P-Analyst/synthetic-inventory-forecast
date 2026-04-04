# ===================================================================
# Imports
# ===================================================================
from pathlib import Path
import kagglehub
import os
from dotenv import load_dotenv
import shutil

# ===================================================================
# Directories
# ===================================================================
REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / 'data'
DATA_DIR.mkdir(exist_ok=True)


# ===================================================================
# Loads
# ===================================================================
env_path = REPO_ROOT / "env" / ".env"
load_dotenv(env_path)

token = os.getenv("KAGGLE_API_TOKEN")
if not token:
    raise RuntimeError("KAGGLE_API_TOKEN was not loaded from env/.env")


# ===================================================================
# Data Download
# ===================================================================

# Download latest version to Kagglehub cache
cache_path = kagglehub.dataset_download("anirudhchauhan/retail-store-inventory-forecasting-dataset")
source_path = Path(cache_path)

# Copy downloaded files to data dir
for file_path in source_path.rglob("*"):
    if file_path.is_file():
        relative_path = file_path.relative_to(source_path)
        target_file = DATA_DIR / relative_path
        target_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file_path, target_file)

print(f"Kaggle Dataset file located at: {DATA_DIR}")