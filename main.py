import discord
import requests
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

startParams = {"command": './home/wisecam/atm9/runserver.sh'}
stopParams = {"command": './home/wisecam/atm9/stopserver.sh'}

headers = {"Authorization": os.getenv("PVEAUTH")}
print(os.getenv("PVEAUTH"))
@client.event
async def on_ready():
    print('we are ready')

@client.event
async def on_message(message):
    if message.content == '!!start server':
        r = requests.post(os.getenv("START_URL"), params=startParams, headers=headers, verify=False)
        if(r.status_code == 200):
            await message.channel.send('starting')
    if message.content == '!!stop server':
        requests.post(os.getenv("STOP_URL"), params=stopParams, headers=headers, verify=False)
        if(r.status_code == 200):
            await message.channel.send('stopping')

client.run(os.getenv("CLIENT_TOKEN"))