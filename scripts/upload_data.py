import sys
from pathlib import Path

import pandas as pd
from pymongo import ReplaceOne

from mlops_practise.logger import get_logger
from mlops_practise.exception import MLOpsException
from mlops_practise.constants import COLLECTION_NAME
from mlops_practise.configuration.mongodb_connection import (
    MongoDBClient
)


logger = get_logger(__name__)

ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "aps_failure_training_set.csv"
)

BATCH_SIZE = 1000


def upload_data():

    mongodb = None

    try:

        logger.info("Reading training dataset")

        df = pd.read_csv(
            DATA_FILE,
            skiprows=20,
            na_values="na"
        )

        logger.info(f"Dataset shape: {df.shape}")

        if df.shape != (60000, 171):
            raise ValueError("Unexpected dataset dimensions")

        if "class" not in df.columns:
            raise ValueError("Target column is missing")

        df = df.astype(object).where(
            pd.notna(df),
            None
        )

        records = df.to_dict(orient="records")

        mongodb = MongoDBClient()

        collection = mongodb.database[COLLECTION_NAME]

        for start in range(0, len(records), BATCH_SIZE):

            batch = records[start:start + BATCH_SIZE]

            operations = []

            for index, record in enumerate(batch, start=start):

                record["_id"] = index

                operations.append(
                    ReplaceOne(
                        {"_id": index},
                        record,
                        upsert=True
                    )
                )

            collection.bulk_write(
                operations,
                ordered=False
            )

            logger.info(
                f"Processed {start + len(batch)} "
                f"of {len(records)} records"
            )

        total_documents = collection.count_documents({})

        logger.info(
            f"Total documents in MongoDB: {total_documents}"
        )

        if total_documents != len(records):
            raise ValueError(
                "Database record count does not match dataset"
            )

        logger.info("Data upload completed successfully")

    except Exception as e:

        logger.exception("Data upload failed")

        raise MLOpsException(e, sys) from e

    finally:

        if mongodb is not None:
            mongodb.close()


if __name__ == "__main__":

    upload_data()