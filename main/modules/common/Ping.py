import discord 
from discord.ext import commands, bridge 

class Ping(commands.Cog):
    def __init__(self, bot):
        self.bot = bot 
    
    @bridge.bridge_command(name="ping", description="Responde com o tempo de resposta do bot.")
    async def ping(self, ctx: bridge.BridgeContext):
        latency = round(self.bot.latency * 1000)  # Latência em milissegundos
        await ctx.respond(f"Pong! Latência: {latency}ms")
def setup(bot):
    bot.add_cog(Ping(bot))