# -*- coding: utf-8 -*-
"""
A simple, text-based stopwatch application created from scratch in Python.
This script uses the built-in `time` module to track and display elapsed time.
"""
import time

class Stopwatch:
    """A class to represent and manage a stopwatch."""

    def __init__(self):
        """Initializes a new stopwatch instance."""
        self.start_time = None
        self.elapsed_time = 0.0
        self.running = False

    def start(self):
        """Starts or resumes the stopwatch."""
        if not self.running:
            self.start_time = time.time() - self.elapsed_time
            self.running = True
            print("Stopwatch started.")
        else:
            print("Stopwatch is already running.")

    def stop(self):
        """Stops or pauses the stopwatch."""
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            self.running = False
            print("Stopwatch stopped.")
            self._display_final_time()
        else:
            print("Stopwatch is not running.")

    def reset(self):
        """Resets the stopwatch to zero."""
        if self.running:
            print("Please stop the stopwatch before resetting.")
        else:
            self.start_time = None
            self.elapsed_time = 0.0
            print("Stopwatch reset.")
            self._display_current_time() # Display 00:00:00

    def _display_current_time(self):
        """
        Calculates and displays the current elapsed time in a formatted way.
        The `\r` (carriage return) moves the cursor to the beginning of the line,
        allowing the next print statement to overwrite the previous one.
        The `end=''` prevents the print function from adding a newline.
        """
        if self.running:
            current_elapsed = time.time() - self.start_time
        else:
            current_elapsed = self.elapsed_time

        # Calculate hours, minutes, seconds, and milliseconds
        hours, rem = divmod(current_elapsed, 3600)
        minutes, seconds = divmod(rem, 60)
        # Use str.format() for consistent padding with zeros
        time_str = "{:0>2}:{:0>2}:{:05.2f}".format(
            int(hours), int(minutes), seconds
        )
        print(f"Elapsed Time: {time_str}", end="\r")

    def _display_final_time(self):
        """Prints the final elapsed time without overwriting."""
        hours, rem = divmod(self.elapsed_time, 3600)
        minutes, seconds = divmod(rem, 60)
        time_str = "{:0>2}:{:0>2}:{:05.2f}".format(
            int(hours), int(minutes), seconds
        )
        print(f"Total Elapsed Time: {time_str}")

def main():
    """Main function to run the stopwatch application."""
    stopwatch = Stopwatch()
    print("\n--- Python Stopwatch ---")
    print("Commands: start, stop, reset, quit")

    try:
        while True:
            # If the stopwatch is running, keep updating the display
            if stopwatch.running:
                stopwatch._display_current_time()
                time.sleep(0.01) # Small delay to reduce CPU usage
            else:
                # Get user input when not running
                command = input("\nEnter a command > ").lower()
                if command == 'start':
                    stopwatch.start()
                elif command == 'stop':
                    # This case is handled when the watch is running,
                    # but we keep it here for clarity. In this state,
                    # it will just print "not running".
                    stopwatch.stop()
                elif command == 'reset':
                    stopwatch.reset()
                elif command == 'quit':
                    print("Exiting stopwatch. Goodbye!")
                    break
                else:
                    print("Unknown command. Please use 'start', 'stop', 'reset', or 'quit'.")

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\nExiting stopwatch. Goodbye!")

if __name__ == "__main__":
    main()
