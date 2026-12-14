from pathlib import Path
import os

# --- FILE SYSTEM PATHS ---
ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / 'data'
MANUAL_DATA_DIR = DATA_DIR / 'manual'
EXPERT_DATA_DIR = DATA_DIR / 'expert'
ACTIVE_DATA_DIR = EXPERT_DATA_DIR
IMAGES_DIR = ACTIVE_DATA_DIR / 'images'
MANIFEST_FILE = 'manifest.json'
MANIFEST_PATH = os.path.join(ACTIVE_DATA_DIR, MANIFEST_FILE)

CHECKPOINTS_DIR = ROOT / 'checkpoints'
DEFAULT_CHECKPOINT_PATH = CHECKPOINTS_DIR / 'picovla_checkpoint.pt'

# --- ENVIRONMENT PARAMETERS ---
GRID_SZ = 10
WINDOW_SZ = 400

# --- ML BACKBONE SETTINGS ---
CHUNK_SZ = 3  # 3 actions (a chunk) at once
DEFAULT_MODEL_ID = 'gpt2'
DEFAULT_VISION_ENCODER = 'google/vit-base-patch16-224'
MAX_TEXT_LENGTH = 32
