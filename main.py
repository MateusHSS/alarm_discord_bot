import discord
from discord.ext import commands, tasks
import datetime
import asyncio
from dotenv import load_dotenv
import os

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

ARQUIVO_AUDIO = 'alarm.mp3'

usuarios_texto = os.getenv('USUARIOS_ALVO_IDS', '')
USUARIOS_ALVO_IDS = [int(id_usuario) for id_usuario in usuarios_texto.split(',') if id_usuario]

# Configura horários
fuso_horario = datetime.timezone(datetime.timedelta(hours=-3))
horarios_texto = os.getenv('HORARIOS_ALARME', '')
HORARIOS_ALARME = []

# Processar o texto dos horários se ele não estiver vazio
if horarios_texto:
    lista_strings_tempo = horarios_texto.split(',')

    for tempo_str in lista_strings_tempo:
        tempo_str = tempo_str.strip()

        if tempo_str:
            hora_str, minuto_str = tempo_str.split(':')

            hora = int(hora_str)
            minuto = int(minuto_str)

            horario_formatado = datetime.time(hour=hora, minute=minuto, tzinfo=fuso_horario)
            HORARIOS_ALARME.append(horario_formatado)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} está online e pronto!')

    if not alarme_diario.is_running():
        alarme_diario.start()


# Loop que roda todos os dias no horário programado
@tasks.loop(time=HORARIOS_ALARME)
async def alarme_diario():
    print("Executando o alarme diário agendado...")
    await tocar_alarme()


# Comando para você forçar o alarme a tocar na hora que quiser
@bot.command()
async def testar(ctx):
    await ctx.send("Procurando usuários para testar o alarme...")
    await tocar_alarme()


# Função principal que procura os usuários na lista e toca o áudio
async def tocar_alarme():
    canal_alvo = None

    # Procura em todos os servidores que o bot está
    for guild in bot.guilds:
        # Percorre a lista de IDs
        for usuario_id in USUARIOS_ALVO_IDS:
            membro = guild.get_member(usuario_id)

            # Verifica se o membro foi encontrado e se está em um canal de voz
            if membro and membro.voice and membro.voice.channel:
                canal_alvo = membro.voice.channel
                print(f"Encontrei o usuário {membro.name} no canal: {canal_alvo.name}!")
                break

        if canal_alvo is not None:
            break

    if canal_alvo is not None:
        try:
            print(f"Entrando no canal {canal_alvo.name}...")
            vc = await canal_alvo.connect()

            print("Tocando o alarme...")
            vc.play(discord.FFmpegPCMAudio(ARQUIVO_AUDIO))

            # Espera o áudio terminar de tocar completamente
            while vc.is_playing():
                await asyncio.sleep(1)

            print("Saindo do canal...")
            await vc.disconnect()

        except Exception as e:
            print(f"Ocorreu um erro ao tentar tocar o áudio: {e}")
            # Garante que o bot se desconecte se algo der errado
            for voice_client in bot.voice_clients:
                if voice_client.guild == canal_alvo.guild:
                    await voice_client.disconnect()
    else:
        print("Ação finalizada: Nenhum dos usuários da lista está em um canal de voz no momento.")

bot.run(os.getenv('DISCORD_API_KEY'))