from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
TEST_FILE = DATA_DIR / "test.csv"
TRAIN_FILE = DATA_DIR / "train.csv"