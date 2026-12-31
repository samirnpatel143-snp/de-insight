
import logging
from pathlib import Path
import pandas as pd

# Create folders
input_folder = Path("data/input")
output_folder = Path("data/output")
log_folder = Path("logs")

output_folder.mkdir(parents=True, exist_ok=True)
log_folder.mkdir(parents=True, exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=log_folder / "data_cleaner.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

from src.cleaner import clean_csv

# Find CSV files
csv_files = list(input_folder.glob("*.csv"))

logger.info("CSV Data Cleaner started")
logger.info("Total CSV files found: %s", len(csv_files))

print(f"Total CSV files found: {len(csv_files)}")

for file in csv_files:

    try:
        logger.info("Processing file: %s", file.name)

        print(f"\nProcessing: {file.name}")

        # Read CSV
        df = pd.read_csv(file)

        # Clean CSV
        df = clean_csv(df)

        # Save output
        output_file = output_folder / f"cleaned_{file.name}"
        df.to_csv(output_file, index=False)

        logger.info("Successfully saved: %s", output_file)
        logger.info("Final rows: %s", len(df))

        print(f"Saved: {output_file}")
        print(f"Final rows: {len(df)}")

    except Exception:
        logger.exception("Failed to process file: %s", file.name)
        print(f"Error processing: {file.name}")

logger.info("CSV Data Cleaner finished")
print("\nAll CSV files processed!")
