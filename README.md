# Server Interaction Bot

discord server bot utilizing Proxmox VE API 

## Requirements

- Python
- A proxmox VE server
- A discord developer account/bot with a client token that has message permissions

Currently this is just used to start and stop my atm9 server remotely for my friends but I plan on extending this to starting/stopping VMs and other practical commands

## Commands

- $start server 
    - first performs a VM check to ensure the VM is running, if it is not running it sends a start POST with a 30 second delay to ensure the VM has ample time to startup before executing any commands as the check can return 'running' before the VM is fully initialized(will implement a cleaner solution later)
    - this command executes a shell script which executes my startserver script in a detached screen which is explicitly named so the stop command can resume this screen and safely exit the server(saves all progress and prevents any data loss)
- $stop server 
    - this command similar to the start executes a shell script, this shell script resumes the screen created by the start script and enters the exit command safely before closing the screen 