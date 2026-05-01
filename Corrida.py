"CORRIDA DE ÔNIBUS"
import os
import random
import time

# Configura TERM se não estiver definida
if 'TERM' not in os.environ:
    os.environ['TERM'] = 'xterm-256color'

VERDE = "\033[32m"
FIM = "\033[0m"

def onibus(n1, n2):
    input = []
    input.append(115 * "-")
    input.append((n1 * " ") + "_______________  " + ((100 - n1) * " ") + "|")
    input.append((n1 * " ") + "|__|__|__|__|__|___ " + ((97  - n1) * " ") + "|")
    input.append((n1 * " ") + "|       TDS       |)" + ((96  - n1) * " ") + "|")
    input.append((n1 * " ") + "|~~~@~~~~~~~~~@~~~|)" + ((95  - n1) * " ") + "|")
    input.append(115 * "_")
    input.append((n2 * " ") + "_______________  " + ((100 - n2) * " ") + "|")
    input.append((n2 * " ") + "|__|__|__|__|__|___ " + ((97  - n2) * " ") + "|")
    input.append((n2 * " ") + "|       ADM       |)" + ((96  - n2) * " ") + "|")
    input.append((n2 * " ") + "|~~~@~~~~~~~~~@~~~|)" + ((95  - n2) * " ") + "|")
    input.append(115 * "_")
    return "\n".join(input)

a = 0
b = 0
vencedor = None

os.system("cls" if os.name == "nt" else "clear")
apresentacao = """ <<<<<<<<<<< Corrida de Ônibus >>>>>>>>>>
                TDS VS ADM """
print(apresentacao)
time.sleep(3)

while a < 97 and b < 97:
    c = random.randint(1, 2)
    if c == 1:
        a += 1
    if c == 2:
        b += 1
    os.system("cls" if os.name == "nt" else "clear")
    print(onibus(a, b))
    time.sleep(0.07)

if a >= 97:
    vencedor = "TDS"
if b >= 97:
    vencedor = "ADM"

print(f"{VERDE}VENCEDOR DA CORRIDA: {vencedor}{FIM}")
