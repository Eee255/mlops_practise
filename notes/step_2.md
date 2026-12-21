Step 2 — Logging and custom exception handling
Now that our project and GitHub setup are complete, we will build the foundation for monitoring and debugging our MLOps application.

In companies, engineers cannot rely on print() statements to identify production failures. They use structured logging and exception handling to understand what happened, where it happened and why it happened.


Instead of manually checking every component, engineers can inspect the logs to identify failures.

Python provides five standard logging levels.
Level	Purpose
DEBUG	Detailed debugging information
INFO	Normal successful operations
WARNING	Potential problems
ERROR	An operation has failed
CRITICAL	A severe application failure


Step 2.6 — Custom exception handling
Why do companies use custom exceptions?
Imagine our data ingestion pipeline fails while retrieving data from MongoDB.

A normal Python exception might display:
ConnectionError: Connection refused


Our custom exception will provide additional context:
MLOpsException: Error occurred in script [data_ingestion.py]
at line [45]: Connection refused


This helps engineers identify the file, line number and original error.