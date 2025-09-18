class CustomError(Exception):
    """A custom exception for demonstration purposes."""
    def __init__(self, message="A custom error occurred"):
        self.message = message
        super().__init__(self.message)

def process_data(data):
    """
    Processes data and demonstrates try-except-finally blocks.
    Raises CustomError if data is empty.
    """
    try:
        if not data:
            raise CustomError("Input data cannot be empty.")
        
        result = 10 / len(data)
        print(f"Data processed successfully. Result: {result}")
        return result
    except CustomError as e:
        print(f"Caught a custom error: {e}")
    except ZeroDivisionError:
        print("Caught a ZeroDivisionError: Cannot divide by zero (data length is zero).")
    except TypeError:
        print("Caught a TypeError: Data is not a sequence type.")
    except Exception as e:
        print(f"Caught an unexpected error: {e}")
    finally:
        print("Execution of process_data complete (finally block).")

if __name__ == "__main__":
    print("--- Test Case 1: Empty data ---")
    process_data([])

    print("
--- Test Case 2: Valid data ---")
    process_data([1, 2, 3, 4, 5])

    print("
--- Test Case 3: Data causing ZeroDivisionError (should not happen with current logic, but for demonstration) ---")
    # This case won't be hit due to CustomError for empty list, but demonstrates the catch
    # For a true ZeroDivisionError, one might pass a non-list empty object or modify the logic.
    # Here, we'll simulate it by passing an empty tuple to bypass the CustomError for list.
    process_data(()) 

    print("
--- Test Case 4: Invalid data type ---")
    process_data("hello")
