import discord
import random
from openai import OpenAI
import requests
import os
import dotenv
dotenv.load_dotenv()


CLE_API = os.getenv("KEY")


openai_client = OpenAI(
    api_key=CLE_API,
    base_url="https://api.voidai.app/v1"
)

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guilds = True

client = discord.Client(intents=intents)

historique = []

@client.event
async def on_ready():
    print(f"le bot {client.user.name} s'est connecté")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!random"):
        parts = message.content.split(" ")
        if len(parts) < 2:
            await message.reply("nombre invalide")
            return

        number_str = parts[1]
        try:
            number = int(number_str)
        except ValueError:
            await message.reply("nombre invalide")
            return

        valeur_aleatoire = random.randint(1, number)
        await message.reply(f"La valeur aleatoire entre 0 et {number} est {valeur_aleatoire}")

    elif message.content.startswith("!ask"):
        question = message.content.replace("!ask ", "", 1)

        historique.append({
            "role": "user",
            "content": question
        })

        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=historique
        )

        response_ai = response.choices[0].message.content

        historique.append({
            "role": "assistant",
            "content": response_ai
        })

        await message.reply(response_ai)

    elif message.content.startswith("!bitcoin"):
        request_response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd").json()
        bitcoin_price = request_response["bitcoin"]["usd"]

        await message.reply(f"le prix du bitcoin actuellement est ${bitcoin_price}")



client.run(os.getenv("TOKEN"))