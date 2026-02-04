import discord
import os
from dotenv import load_dotenv
from ProxmoxService import ProxmoxService
import time
load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


prox = ProxmoxService()

print(os.getenv("PVEAUTH"))
@client.event
async def on_ready():
    print('we are ready')

@client.event
async def on_message(message):
    if message.content == '$start server':
        status = prox.check_minecraft_vm()
        
        if(status != "running"):
            await message.channel.send("starting VM, please wait...")
        attempts = 0
        MAX_RETRY = 3       
        
        while status != "running" and attempts < MAX_RETRY:
            attempts += 1
            prox.start_minecraft_vm()
            time.sleep(30)
            status = prox.check_minecraft_vm()
        if (attempts == 3):
            await message.channel.send('COULD NOT START VM')
        start_server_response = prox.start_minecraft_server()
        if(start_server_response == 200):
            print('yep')
            await message.channel.send('starting server')

    if message.content == '$stop server':
        stop_server_response = prox.stop_minecraft_server()
        if (stop_server_response == 200):
            await message.channel.send('stopping server')

client.run(os.getenv("CLIENT_TOKEN"))