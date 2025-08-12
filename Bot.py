import discord
from discord.ext import commands
import requests
import random
import  Secret
from datetime import datetime


intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='?', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Estamos dentro! {bot.user}")

# Evento cuando un nuevo miembro se une al servidor
@bot.event
async def on_member_join(member):
    # Buscar el canal de 'bienvenidos' o el canal que desees
    channel = discord.utils.get(member.guild.text_channels, name='bienvenidos')
    
    if channel:
        # Crear un embed para un mensaje más atractivo
        embed = discord.Embed(
            title="¡Bienvenido a la familia, " + member.name + "!",  # Título
            description=f"¡Nos alegra tenerte con nosotros! 🌟\n\n"
                        f"¡Esperamos que disfrutes de tu tiempo aquí y hagas grandes amigos! 💬💖\n"
                        f"No olvides leer las reglas y pasar a presentarte en el canal de #presentaciones.\n\n"
                        f"¡Si tienes alguna duda, no dudes en preguntar a los moderadores! 🙌",
            color=discord.Color.green()  # Color verde, puedes cambiarlo
        )

        # Agregar un campo con el nombre de usuario del miembro y un emoji
        embed.add_field(name="¡Aquí estás!", value=f"**{member.mention}**", inline=False)
        embed.set_footer(text="¡Que tengas un gran día! 🌞")
        embed.set_thumbnail(url=member.avatar.url)  # Agregar la foto de perfil del miembro como miniatura

        # Enviar el mensaje en el canal de 'bienvenidos'
        await channel.send(embed=embed)


@bot.event
async def on_member_remove(member):
    # Aquí debes reemplazar 'TU_CANAL_ID' con el ID real del canal donde quieres enviar el mensaje de despedida
    channel_id = 'ID CANAL'  # ID del canal de despedidas
    channel = member.guild.get_channel(int(channel_id))  # Obtiene el canal usando el ID

    if channel:
        embed = discord.Embed(
            title="¡Hasta luego, " + member.name + "!",  # Título del embed
            description=f"**{member.name}** ha decidido dejar el servidor. 😔\n\n"
                        f"¡Te deseamos lo mejor en tu camino y esperamos verte de nuevo pronto! 🌟",
            color=discord.Color.red()  #Elegir un color que te guste
        )
        
        # Agregar un campo con el nombre de usuario del miembro y un emoji
        embed.add_field(name="¡Adiós!", value=f"**{member.mention}**", inline=False)
        embed.set_footer(text="¡Que tengas un excelente día! 👋")
        embed.set_thumbnail(url=member.avatar.url)  # Foto de perfil del miembro

        # Enviar el mensaje en el canal de despedidas
        await channel.send(embed=embed)
    else:
        print(f"Error: No se encontró el canal con ID {channel_id}")


@bot.command()
async def poke(ctx, arg):
    try:
        pokemon = arg.split(" ",1)[0].lower()
        result = requests.get("https://pokeapi.co/api/v2/pokemon/"+pokemon)
        if result.text == "Not Found":
            await ctx.send("Pokemon no encontrado")
        else:
            image_url = result.json()['sprites']['front_default']
            print(image_url)
            await ctx.send(image_url)

    except Exception as e:
        print("Error: ", e)


@poke.error
async def error_type(ctx, error):
    if isinstance(error, commands.errors.MissingRequiredArgument):
        await ctx.send("Por favor, proporciona el nombre de un Pokémon.")


@bot.command()
async def proble_clima(ctx):
    await ctx.send("🌍 Escribe un problema climático (ejemplo: 'deforestación', 'contaminación del aire'): ")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await bot.wait_for('message', check=check, timeout=60)
        problema = msg.content.lower()

        # Respuestas básicas simuladas según el problema
        soluciones = {
            "deforestación": "🌳 Una solución sería reforestar las áreas afectadas, proteger bosques y promover leyes más estrictas.",
            "contaminación del aire": "💨 Reducir el uso de combustibles fósiles, fomentar el transporte público y energías limpias.",
            "calentamiento global": "🌡️ Disminuir emisiones de CO₂, cambiar a energías renovables y promover políticas sostenibles.",
        }

        respuesta = soluciones.get(problema, "🔎 Lo investigaré... Una posible solución es educar, legislar y actuar localmente.")
        await ctx.send(f"💡 Solución sugerida:\n```{respuesta}```")

    except Exception as e:
        await ctx.send(f"⏰ Tiempo agotado o error: {e}")


@bot.command(name='help')
async def help(ctx):
    ayuda_embed = discord.Embed(
        title="📜Comandos disponibles",
        description="Aquí tienes una lista de comandos:",
        color=discord.Color.green()
    )
    ayuda_embed.add_field(name="?help", value="Muestra este mensaje de ayuda", inline=False)
    ayuda_embed.add_field(name="?saludo", value="El bot te saluda", inline=False)
    ayuda_embed.add_field(name="?limpiar", value="El bot limpia el chat", inline=False)
    # Agrega aquí más comandos...
    ayuda_embed.add_field(name="?ping", value="Verifica la latencia del bot.", inline=False)
    ayuda_embed.add_field(name="?info", value="Muestra información del servidor.", inline=False)
    ayuda_embed.add_field(name="?user", value="Muestra información del usuario.", inline=False)
    ayuda_embed.add_field(name="?hora", value="Muestra la hora actual.", inline=False)
    ayuda_embed.add_field(name="?miembros", value="Muestra el estado de los miembros del servidor.", inline=False)

    await ctx.send(embed=ayuda_embed)

@bot.command(name='saludo')
async def saludo(ctx):
    await ctx.send(f"¡Hola {ctx.author.mention}! 👋")

@bot.command(name="limpiar")
async def limpiar(ctx):
    await ctx.channel.purge()
    await ctx.send("Chat limpiado.", delete_after=3)

@bot.command(name='ping')
async def ping(ctx):
    latency = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latencia: {latency}ms")

@bot.command(name='info')
async def info(ctx):
    server = ctx.guild
    await ctx.send(f"📌 Nombre del servidor: **{server.name}**\n👥 Miembros: **{server.member_count}**")

@bot.command(name='user')
async def user(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(
        title=f"Información de {member.display_name}",
        color=discord.Color.blue()
    )
    embed.add_field(name="🆔 ID", value=member.id, inline=True)
    embed.add_field(name="📅 Cuenta creada", value=member.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="🎉 Miembro desde", value=member.joined_at.strftime("%d/%m/%Y"), inline=True)
    await ctx.send(embed=embed)

@bot.command(name='hora')
async def hora(ctx):
    ahora = datetime.now().strftime("%H:%M:%S")
    await ctx.send(f"🕒 La hora actual es: **{ahora}**")

@bot.command(name='miembros')
async def miembros(ctx):
    online = len([m for m in ctx.guild.members if m.status == discord.Status.online])
    offline = len([m for m in ctx.guild.members if m.status == discord.Status.offline])
    total = ctx.guild.member_count

    embed = discord.Embed(title="📊 Estado de los miembros", color=discord.Color.gold())
    embed.add_field(name="🟢 En línea", value=online)
    embed.add_field(name="⚪ Desconectado", value=offline)
    embed.add_field(name="👥 Total", value=total)
    await ctx.send(embed=embed)

bot.run(Secret.TOKEN)