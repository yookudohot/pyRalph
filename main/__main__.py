
"""
Discord Imports
"""
import discord 
from discord.ext import commands
from discord.ext import bridge
"""
Local Imports
"""
from __supp__ import Token, Prefix 
"""
Random/Outras Imports
"""
import time 
import colorama
import os 
import pathlib



colorama.init(autoreset=True)
client = bridge.Bot(command_prefix=Prefix, intents=discord.Intents.all())



def load_cogs(base_folder="modules"):
    base_path = pathlib.Path(__file__).parent / base_folder
    root_path = pathlib.Path(__file__).parent


    for path in base_path.rglob("*.py"):
        if path.name.startswith("__"):
            continue

        relative = path.relative_to(root_path).with_suffix("")

        extension = ".".join(relative.parts)

        try:
            client.load_extension(extension)
            print(f"{colorama.Fore.GREEN}{colorama.Back.BLACK}[OK] Loaded: {extension}")
        except Exception as e:
            print(f"{colorama.Fore.RED}{colorama.Back.BLACK}[ERRO] {extension}: {e}")

""" Itera automaticamente por todas as cogs na pasta 'modules' e suas subpastas"""


@client.event
async def on_ready():
    print(f"{colorama.Fore.GREEN}{colorama.Back.BLACK} [/ ⚠️// ] {client.user} está Online.")

@client.event 
async def on_close():
    print(f"[🔴] || [INFO] {colorama.Fore.RED}{colorama.Back.BLACK}{client.user} foi desconectado.")

if __name__ == "__main__":
    load_cogs("") # carrega as cogs
    client.run(Token)
### Xd Finalmente fiz ele rodar com os cogs! Agora só falta fazer com que ele exclua __pycache__ automaticamente ksksksksk ###