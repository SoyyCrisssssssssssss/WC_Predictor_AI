from pathlib import Path

from src.config.settings import RAW_DATA

from src.data.collector import DataCollector


collector = DataCollector()

df = collector.create_empty_database()

collector.save_database(
    df,
    RAW_DATA / "teams.csv"
)