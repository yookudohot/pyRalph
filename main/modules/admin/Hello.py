from discord.ext import commands, bridge 
class Hello(commands.Cog):
    def __init__(self, bot):
        self.bot = bot 
    
    @bridge.bridge_command(name="hello", description="responde com uma saudação.")
    async def hello(self, ctx: bridge.BridgeContext):
        await ctx.respond("Olá! Como posso ajudar você hoje?")
    

def setup(bot):
    bot.add_cog(Hello(bot))