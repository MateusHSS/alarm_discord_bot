# Alarm Discord Bot

## Descrição

Este é um bot para Discord que toca um alarme em canais de voz nos horários programados para usuários específicos. O bot entra no canal de voz onde um dos usuários alvo está conectado e reproduz o arquivo de áudio `alarm.mp3`.

## Funcionalidades

- **Alarmes diários agendados**: Configura horários específicos para tocar o alarme automaticamente.
- **Comando de teste**: Permite forçar o toque do alarme manualmente via comando `!testar`.
- **Integração com voz**: Conecta-se a canais de voz e reproduz áudio usando FFmpeg.

## Pré-requisitos

- Python 3.8 ou superior
- Biblioteca `discord.py`
- Biblioteca `python-dotenv`
- FFmpeg instalado no sistema (para reprodução de áudio)

## Instalação

1. Clone este repositório:
   ```
   git clone https://github.com/seu-usuario/alarm_discord_bot.git
   cd alarm_discord_bot
   ```

2. Instale as dependências:
   ```
   pip install discord.py python-dotenv
   ```

3. Certifique-se de que o arquivo `alarm.mp3` está na raiz do projeto.

4. Instale o FFmpeg:
   - No Windows: Baixe do site oficial do FFmpeg e adicione ao PATH.
   - No Linux/Mac: Use o gerenciador de pacotes (ex: `sudo apt install ffmpeg`).

## Configuração

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```
DISCORD_API_KEY=seu_token_do_bot_aqui
USUARIOS_ALVO_IDS=id_do_usuario1,id_do_usuario2,id_do_usuario3
HORARIOS_ALARME=08:00,12:00,18:00
```

- `DISCORD_API_KEY`: Token do seu bot do Discord (obtenha em https://discord.com/developers/applications).
- `USUARIOS_ALVO_IDS`: Lista de IDs dos usuários alvo, separados por vírgula.
- `HORARIOS_ALARME`: Lista de horários para tocar o alarme, no formato HH:MM, separados por vírgula. O fuso horário é UTC-3 (Brasília).

## Uso

1. Execute o bot:
   ```
   python main.py
   ```

2. O bot ficará online e aguardará os horários programados para tocar o alarme.

3. Para testar manualmente, use o comando `!testar` em um canal de texto do servidor onde o bot está.

## Permissões do Bot

Certifique-se de que o bot tem as seguintes permissões no servidor Discord:
- Ler mensagens
- Conectar-se a canais de voz
- Falar em canais de voz
- Usar comandos slash (opcional)

## Contribuição

Sinta-se à vontade para contribuir com melhorias ou relatar issues.

## Licença

Este projeto é distribuído sob a licença MIT.
