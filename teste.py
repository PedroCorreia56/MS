import pynetlogo
import time
# a linha abaixo é para linux
import os 

# Initialize NetLogo connection with GUI
# decomentar esta linha para windows
# netlogo = pynetlogo.NetLogoLink(gui=True)

# a linha abaixo é para linux
netlogo = pynetlogo.NetLogoLink(gui=True, netlogo_home='/home/mariana-solange/Downloads/NetLogo-6.4.0-64' )

# Load the NetLogo model
netlogo.load_model('Traffic_Intersection_teste.nlogo')

# Add a small delay
time.sleep(1)

# Set up NetLogo
try:
    netlogo.command('setup')  # This runs the setup procedure in NetLogo
    print("Setup successful")
except Exception as e:
    print(f"Error during setup: {e}")
    netlogo.kill_workspace()
    exit(1)

def update_lights(new_light_settings,traffic_data):
    # This function determines the new light settings based on the traffic data
    # We're using NetLogo's logic here, but you could implement your own if desired

    print("Traffic data:", traffic_data)
    
    # Change the corresponding light settings based on the traffic data
    # For example, if the traffic is high, set the lights to red
    # You can implement your own logic here
    if(traffic_data[0]>traffic_data[1]):
        new_light_settings[0]=1
        new_light_settings[1]=2
    elif(traffic_data[0]<traffic_data[1]):
        print("entrou")
        new_light_settings[0]=2
        new_light_settings[1]=1
    
    return new_light_settings


# Main simulation loop
for tick in range(1000):  # Run for 1000 ticks
    # Step 1: Get the current traffic data from NetLogo
    traffic_data = netlogo.report('get-all-traffic-data')
    
    # Step 2: Determine the new light settings based on traffic data
    # We're using NetLogo's logic here, but you could implement your own if desired
    new_light_settings = netlogo.report('python:get-light-settings []')
    
    new_light_settings=update_lights(new_light_settings,traffic_data)
    # Step 3: Send the new light settings to NetLogo
    netlogo.command(f'update-lights {new_light_settings}')
    
    # Step 4: Advance the NetLogo simulation by one tick
    netlogo.command('go')

    # Optional: Add a pause between ticks if needed
    time.sleep(0.1)

