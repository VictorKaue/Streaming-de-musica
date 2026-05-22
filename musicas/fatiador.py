import ffmpeg
import os

# 1. Descobre a pasta onde este script (fatiador.py) está salvo fisicamente
DIRETORIO_DO_SCRIPT = os.path.dirname(os.path.abspath(__file__))

# 2. Garante que ele vai procurar a música na MESMA pasta onde o script está
# Se a música estiver na raiz do projeto, mude para: os.path.join(os.path.dirname(DIRETORIO_DO_SCRIPT), "music-sample-320kbps.mp3")
arquivo_original = os.path.join(DIRETORIO_DO_SCRIPT, "music-sample-320kbps.mp3")

# Define a pasta de saída (será criada uma subpasta na mesma pasta do script)
pasta_saida = os.path.join(DIRETORIO_DO_SCRIPT, "output_hls")

# Cria a pasta de saída se ela não existir
os.makedirs(pasta_saida, exist_ok=True)

print(f"Buscando arquivo em: {arquivo_original}")
print(f"Gerando arquivos em: {pasta_saida}")
print("Iniciando o fatiamento HLS Adaptativo...")

if not os.path.exists(arquivo_original):
    print(f"\n❌ ERRO: O arquivo '{arquivo_original}' não foi encontrado!")
    print("Certifique-se de mover o arquivo .mp3 para a mesma pasta do script.\n")
    exit(1)

# Abre o arquivo original
input_audio = ffmpeg.input(arquivo_original)

# Divide o áudio em duas trilhas idênticas na memória (asplit)
audio_split = input_audio.audio.filter_multi_output('asplit', 2)
v1 = audio_split[0]
v2 = audio_split[1]

# Mapeia os outputs e aplica as configurações do HLS
processo = (
    ffmpeg.output(
        v1, v2,
        os.path.join(pasta_saida, "stream_%v.m3u8"),
        format="hls",
        hls_time=6,
        hls_playlist_type="vod",
        hls_flags="independent_segments",
        master_pl_name="master.m3u8",
        var_stream_map="a:0 a:1"
    )
    .global_args('-c:a:0', 'aac', '-b:a:0', '64k')
    .global_args('-c:a:1', 'aac', '-b:a:1', '192k')
    .overwrite_output()
)

# Executa o comando
processo.run()

print("\n✨ Fatiamento concluído com sucesso!")