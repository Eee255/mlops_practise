import os
import sys

from dotenv import load_dotenv
from pymongo import MongoClient

from mlops_practise.logger import get_logger
from mlops_practise.exception import MLOpsException
from mlops_practise.constants import (
    DATABASE_NAME,
    MONGODB_URL_KEY
)


logger = get_logger(__name__)


class MongoDBClient:

    def __init__(self):

        self.client = None

        try:
            load_dotenv()

            mongodb_url = os.getenv(MONGODB_URL_KEY)

            if not mongodb_url:
                raise ValueError(
                    "MongoDB connection string is missing"
                )

            self.client = MongoClient(
                mongodb_url,
                serverSelectionTimeoutMS=5000
            )

            self.client.admin.command("ping")

            self.database = self.client[DATABASE_NAME]

            logger.info("MongoDB connection successful")

        except Exception as e:

            if self.client is not None:
                self.client.close()

            logger.exception("MongoDB connection failed")

            raise MLOpsException(e, sys) from e

    def close(self):

        if self.client is not None:
            self.client.close()
            logger.info("MongoDB connection closed")

if __name__ == "__main__":
    print("Testing MongoDB connection...")

    mongodb = MongoDBClient()

    print("MongoDB connected successfully!")

    mongodb.close()