import pynetlogo
import time
# a linha abaixo é para linux
import os 
import pandas as pd
import matplotlib.pyplot as plt
import csv
# Initialize NetLogo connection with GUI
# decomentar esta linha para windows
# netlogo = pynetlogo.NetLogoLink(gui=True)

# a linha abaixo é para linux
netlogo = pynetlogo.NetLogoLink(gui=True, netlogo_home='C:/Program Files/NetLogo 6.4.0')

# Load the NetLogo model
netlogo.load_model('Traffic Intersection_dev.nlogo')

# Add a small delay
time.sleep(1)

# Path to your NetLogo installation
netlogo_home = "/path/to/netlogo"


# Run setup
netlogo.command("setup")  # Replace 'setup' with your model's initialization procedure

# Define the number of simulation steps before calling the function
X = 100  # Replace with your desired time steps

# Advance the model for X time steps
for _ in range(X):
    netlogo.command("go")  # Replace 'go' with your model's step procedure

# Call the 'get-lights' function after X steps
lights_data = netlogo.report("get-lights")

print(lights_data)
# Convert the result to a pandas DataFrame for easier manipulation
import pandas as pd

    # Define the column names (header)
columns = ["who", "traffic-input", "traffic-output", "cars-waiting-time", "avg-waiting-time"]

# Transpose the data to create columns from rows
transposed_data = list(zip(*lights_data))  # This will transpose the list of lists

# Create a DataFrame from the transposed data
df = pd.DataFrame(transposed_data, columns=columns)

# Write the DataFrame to a xlxs file
df.to_excel("lights_data.xlsx", index=False)


""" 
# Print and plot the data (optional)
print(df)
df.plot(kind="bar", figsize=(10, 6))
 """