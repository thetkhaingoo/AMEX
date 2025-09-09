import pandas as pd

# Load the July statement
july_df = pd.read_csv("Amex0409-0509.csv")

# Load the original and mapped reference files
original_df = pd.read_csv("Amex0510-0608.csv")
mapped_df = pd.read_csv("AMEX0510-0608Mapped.csv")

# Create a mapping from Description to Reference using the mapped file
description_to_reference = mapped_df.set_index("Description")["Reference"].to_dict()

# Make Amounts negative
july_df["Amount"] = -july_df["Amount"].abs()

# Replace Reference values based on Description
july_df["Reference"] = july_df["Description"].map(description_to_reference)

# Save the processed file
output_filename = "Processed_AMEX_July_Statement.csv"
july_df.to_csv(output_filename, index=False)

print(f"Processed file saved as {output_filename}")

