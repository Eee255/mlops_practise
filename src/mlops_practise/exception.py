import sys # sys provides access to Python's exception information.
from types import ModuleType # ModuleType is used as a type hint because we will pass the sys module into our function.
# Both are built-in Python modules. No additional installation is required.

# Retrieve exception information

def error_message_detail(
        error: Exception,
        error_detail: ModuleType
) -> str:
    _, _, exc_tb = error_detail.exc_info()

    '''
    The exc_info() function returns three values.
        Value	            Example
        Exception type	    ZeroDivisionError
        Exception value	d   ivision by zero
        Traceback           Information about where the error occurred
        We use _ for the first two values because we only need the traceback here.

    '''
    # Handle missing traceback
    if exc_tb is None:
        return str(error)

    # Find the original error location
    while exc_tb.tb_next is not None:
        exc_tb = exc_tb.tb_next

    '''
    The while loop travels through the traceback to find the innermost recorded error location.
    
    '''

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    '''
    Extract the filename and line number

    Attribute	    Purpose
    tb_frame	    Execution frame
    f_code	        Python code object
    co_filename	    Source file path
    tb_lineno	    Line number of the error

    '''

    error_message = (
        f"Error occurred in script [{file_name}] "
        f"at line [{line_number}]: {error}"
    )

    return error_message



# Create our custom exception class
# We are creating our own exception class by inheriting Python's built-in Exception class.
class MLOpsException(Exception):

    def __init__(
        self,
        error_message: Exception,
        error_detail: ModuleType
    ):
        self.error_message = error_message_detail(
            error_message,
            error_detail
        ) # Calls our function to generate the detailed error message.

        super().__init__(self.error_message) # Passes our formatted message to the parent Exception class.


# Test logging and exception handling together
'''


if __name__ == "__main__":

    from mlops_practise.logger import get_logger

    logger = get_logger(__name__)

    try:
        logger.info("Starting exception handling test")

        result = 10 / 0

    except Exception as e:
        logger.exception("Exception handling test failed")

        raise MLOpsException(e, sys) from e


'''