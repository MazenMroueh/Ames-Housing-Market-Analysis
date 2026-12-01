from pathlib import Path
import requests

URL = "https://huggingface.co/datasets/t22000t/house-prices-tabular/resolve/main/train.csv"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "train.csv"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
response = requests.get(URL, timeout=60)
response.raise_for_status()

if "SalePrice" not in response.text.splitlines()[0]:
    raise ValueError("Downloaded file is not the expected Ames Housing training CSV.")

OUTPUT.write_bytes(response.content)
print(f"Dataset saved to: {OUTPUT}")
