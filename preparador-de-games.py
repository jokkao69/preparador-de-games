import os
import subprocess
import sys

# rootebas 

if os.geteuid() != 0:
    print('como esse script é um script de instalação, ele precisa ser rodado com sudo ou como root')
    sys.exit(1)

# distro:

detector_de_distro = {}

with open("/etc/os-release", "r") as f:
    for linha in f:
        if "=" in linha:
            chave, valor = linha.strip().split("=", 1)
            detector_de_distro[chave] = valor.strip('"')

ID = detector_de_distro.get("ID")
ID_LIKE = detector_de_distro.get("ID_LIKE")
if ID == "arch":
    gerenciador_de_pacotes = 'pacman'
elif 'arch' in ID_LIKE:
    gerenciador_de_pacotes = 'pacman'
elif ID == 'debian':
    gerenciador_de_pacotes = 'apt'
elif 'debian' in ID_LIKE:
    gerenciador_de_pacotes = 'apt'
elif 'fedora' in ID_LIKE:
    print('dnf ainda não é suportado')
    sys.exit(1)
elif ID == 'fedora':
    print('dnf ainda não é suportado')
    sys.exit(1)
elif ID == 'alpine':
    print('apk ainda não é suportado')
    sys.exit(1)
elif 'alpine' in ID_LIKE:
    print('apk ainda não é suportado')
    sys.exit(1)
else:
    print('sua distro não foi se quer pensada por esse codigo, caso queira sugerir alguma distro, pode me mandar no simpleX (https://smp17.simplex.im/a#kEYgRWgqapkweTi_RFtM9PWmhQI5dHbB3bPLnNJe0Ko)')
    sys.exit(1)
print('olá, isso é um projeto pessoal meu que tenta fazer a instalação das coisas nessesaria para jogar no linux seja mais tranquila.')
print('seu gerenciador de pacotes é o ', gerenciador_de_pacotes, 'correto? caso não seja, por favor, dê ctrl + c')
print('irei fazer algumas perguntas basicas para a instalação, primeiro, qual é a sua gpu? suporte apenas a amd, intel e nvidia por enquanto')
print('qual a sua gpu?')
gpu = input().strip().lower() 

# pacotes das gpus e dos games (por distro)

pacote_amd_arch = ['mesa', 'vulkan-radeon', 'lib32-mesa', 'lib32-vulkan-radeon', 'linux-firmware-amdgpu']
pacote_amd_debian = ['mesa-vulkan-drivers', 'libgl1-mesa-dri', 'libglx-mesa0', 'firmware-amd-graphics']
pacote_amd_fedora = ['mesa-dri-drivers', 'mesa-vulkan-drivers', 'mesa-va-drivers', 'linux-firmware']
pacote_intel_arch = ['mesa', 'vulkan-intel', 'intel-media-driver', 'libva', 'intel-gpu-tools']
pacote_intel_debian = ['mesa-vulkan-drivers', 'libgl1-mesa-dri', 'intel-media-va-driver', 'libva2', 'intel-gpu-tools']
pacote_intel_fedora = ['mesa-dri-drivers', 'mesa-vulkan-drivers', 'intel-media-driver', 'libva', 'intel-gpu-tools']
pacote_nvidia_arch = ['mesa', 'nvidia', 'nvidia-prime', 'nvidia-utils', 'lib32-nvidia-utils', 'vulkan-icd-loader']
pacote_nvidia_debian = ['nvidia-driver', 'nvidia-vulkan-icd', 'libglx-mesa0']
pacote_nvidia_fedora = ['akmod-nvidia', 'xorg-x11-drv-nvidia', 'xorg-x11-drv-nvidia-libs']
pacote_games_arch = ['wine', 'heroic', 'steam', 'dxvk', 'mangohud']
pacote_games_debian = ['wine', 'steam-installer', 'dxvk', 'mangohud']
pacote_games_fedora = ['wine', 'steam', 'dxvk', 'mangohud']
pacote_sem_gpu = []

# instalação pacman

if gerenciador_de_pacotes == 'pacman':
    if gpu == 'amd':
        print('Você ira baixando mesa, vulkan-radeon, lib32-mesa, lib32-vulkan-radeon, linux-firmware-amdgpu, steam, wine, dxvk e mangohud')
        pacotes_amd_arch = pacote_amd_arch + pacote_games_arch
        resultadu = input('Você tem certeza? [s ou n]')
        if resultadu.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
            ['pacman', '-S', '--needed', *pacotes_amd_arch],
            text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadu.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('Instalação cancelada')
            sys.exit(1)
    elif gpu == 'nvidia':
        print('Você ira baixando mesa, nvidia, nvidia-prime, nvidia utils, lib32-nvidia-utils e vulkan-icd-loader')
        pacotes_nvidia_arch = pacote_nvidia_arch + pacote_games_arch
        resultadu = input('Você tem certeza? [s ou n] ')
        if resultadu.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
            ['pacman', '-S', '--needed', *pacotes_nvidia_arch],
            text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadu.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('Instalação cancelada')
            sys.exit(1)
    elif gpu == 'intel':
        print('Você ira baixando mesa, vulkan-intel, intel-media-driver, libva, intel-gpu-tools')
        pacotes_intel_arch = pacote_intel_arch + pacote_games_arch
        resultadu = input('Você tem certeza? [s ou n] ')
        if resultadu.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
                ['pacman', '-S', '--needed', *pacotes_intel_arch],
                text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadu.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('Nenhum pacote selecionado para instalação.')
    elif gpu not in ['amd', 'nvidia', 'intel']:
        print('gpu não reconhecida, você ira baixar apenas as dependencias que não tem ligamento com a gpu, sendo elas steam, wine, dxvk e mangohub, o heroic será futuramente implementado, eu enfrento problemas por causa da instalação via flatpak dele')
        pacotes_sem_gpu = pacote_sem_gpu + pacote_games_arch
        resultadu = input('Você tem certeza? [s ou n] ')
        if resultadu.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
                ['pacman', '-S', '--needed', *pacotes_sem_gpu],
                text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadu.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('instalação cancelada')
            sys.exit(1)

# instalação apt

elif gerenciador_de_pacotes == "apt":
    if gpu == 'amd':
        print('Você ira baixando mesa, vulkan-radeon, lib32-mesa, lib32-vulkan-radeon, linux-firmware-amdgpu, steam, wine, dxvk e mangohud')
        pacotes_amd_debian = pacote_amd_debian + pacote_games_debian
        resultadou = input('Você tem certeza? [s ou n] ')
        if resultadou.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
                ['apt', 'install', '--no-install-recommends', *pacotes_amd_debian],
                text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadou.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('instalação cancelada.')
            sys.exit(1)
    elif gpu == 'nvidia':
        print('Você ira baixando nvidia-driver, nvidia-vulkan-icd, libglx-mesa0, steam, wine, dxvk e mangohud')
        pacotes_nvidia_debian = pacote_nvidia_debian + pacote_games_debian
        resultadou = input('Você tem certeza? [s ou n] ')
        if resultadou.strip().lower() in ['s', 'sim']:
            resultado = subprocess.run(
                ['apt', 'install', '--no-install-recommends', *pacotes_nvidia_debian],
                text=True
            )
            print(f'Código de saída: {resultado.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadou.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('instalação cancelada.')
            sys.exit(1)
    elif gpu == 'intel':
        print('Você ira baixando mesa, vulkan-intel, intel-media-driver, libva, intel-gpu-tools, steam, wine, dxvk e mangohud')
        pacotes_intel_debian = pacote_intel_debian + pacote_games_debian
        resultadou = input('Você tem certeza? [s ou n] ')
        if resultadou.strip().lower() in ['s', 'sim']:
            resultadoo = subprocess.run(
                ['apt', 'install', '--no-install-recommends', *pacotes_intel_debian],
                text=True
            )
            print(f'Código de saída: {resultadoo.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadou.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('instalação cancelada.')
            sys.exit(1)
    else:
        print('gpu não encontrada, irei instalar apenas os pacotes de jogos')
        pacotes_sem_gpu = pacote_sem_gpu + pacote_games_debian
        resultadou = input('Você tem certeza? [s ou n] ')
        if resultadou.strip().lower() in ['s', 'sim']:
            resultadoo = subprocess.run(
                ['apt', 'install', '--no-install-recommends', *pacotes_sem_gpu],
                text=True
            )
            print(f'Código de saída: {resultadoo.returncode}')
            print('se apareceu 0 no na mensagem acima, deu certo, se apareceu algo diferente, deu errado')
        elif resultadou.strip().lower() in ['n', 'nao', 'não']:
            print('instalação cancelada')
            sys.exit(1)
        else:
            print('instalação cancelada.')
            sys.exit(1)
# o que esperar e o que não esperar desse projeto
# o que esperar:
# um projeto feito com dedicação e por amor ao open soure
# um projeto feito pensando em pessoas leigas e preguiçosos
# futuramente, terá gui
# o que NÃO esperar:
# um projeto que ira abranger distros alem de arch, debian, fedora, alpine e suas variantes
# um projeto que suporte gpus alem de amd, nvidia e intel