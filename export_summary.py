# =====================================
# FUNCTION 7: EXPORT SUMMARY TO FILE (Member 5)
# =====================================
# Writes build_summary() output from generate_summary.py to summary.txt (remove import when merged)
from generate_summary import build_summary


# MAIN FUNCTION: save the listening summary to summary.txt
def export_summary():

    print("\n===== EXPORT SUMMARY =====")

    # ---------- STEP 1: Build the summary ----------
    lines = build_summary()

    # If the summary could not be created (for example a data file is
    # missing), build_summary() already printed the reason. Nothing is
    # exported, so no empty summary.txt is created.
    if lines is None:
        return

    # ---------- STEP 2: Write the summary to summary.txt ----------
    # "w" (write) creates the file, or replaces the old one, so summary.txt
    # always holds the latest summary.
    try:
        with open("summary.txt", "w") as file:
            file.write("===== LISTENING SUMMARY =====\n")

            for line in lines:
                file.write(line + "\n")

    except OSError:
        print("Error: Unable to write summary.txt. Check that the file is not open or protected.")
        return

    # ---------- STEP 3: Confirm and show what was saved ----------
    print("Summary exported successfully to summary.txt!")
    print("\nFile contents:")
    print("===== LISTENING SUMMARY =====")

    for line in lines:
        print(line)


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    export_summary()