from discord.ext import commands
import asyncio

class CommandsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.setup_complete = False
    @commands.command()
    async def commande(self,context):
        await context.send("- Voici toutes les commandes avec lesquelles je suis capable d'interagir :\n   - !bonjour --> Je réponds \"Salut !\"\n   - !ping --> Je réponds \"Pong !\"\n   - !pong --> Je réponds \"Tu as oublié \"Ping\" avant !\"\n   - repete n msg --> Je répète n fois le message \"msg\"\n   - !addition n1 n2 --> Je donne le résultat de l'addition de \"n1\" et de \"n2\"\n- D'autres sont à venir…")

    @commands.command()
    async def ping(self,context):
        await context.send("Pong !")

    @commands.command()
    async def repete(self,context,nb,*,msg):
        try:
            nb = int(nb)
            for i in range(1,nb+1):
                await context.send(f"{i}. {msg}")
                asyncio.sleep(0.5)
        except Exception as e:
            print(e)

    @commands.command()
    async def pong(self,context):
        await context.send("Tu as oublié \"Ping\" avant !")
    
    @commands.command()
    async def bonjour(self,context):
        await context.send("Salut !")

    @commands.command()
    async def hell_nah(self,context):
        await context.send("Hell YEAH!")
    
    @commands.command()
    async def addition(self,context,n1=None,n2=None):
        if n1 == None or n2 == None:
            await context.send("Tu n'as pas précisé tous les nombres !")
        else:
            try:
                n1,n2 = int(n1),int(n2)
                await context.send(f"{n1} + {n2} = {n1+n2} !\nSimple non ?")
            except Exception as e:
                await context.send("Erreur ! Réessaie...")
                print(e)

async def setup(bot):
    await bot.add_cog(CommandsCog(bot))