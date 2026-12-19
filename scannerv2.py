import socket
import sys

# Couleurs ANSI
VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
BLEU = "\033[94m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
BLANC = "\033[97m"
RESET = "\033[0m"
GRAS = "\033[1m"

# Services connus
services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-ALT"
}

# 1) Titre
print(CYAN + "=" * 55 + RESET)
print(GRAS + MAGENTA + " TCP PORT SCANNER - IPv4 / IPv6" + RESET)
print(CYAN + "=" * 55 + RESET)

# 2) Demander l'adresse IP
ip_cible = input(
    JAUNE + "\n[?] Saisir l'adresse IP cible : " + RESET
).strip()

# 3) Détecter le type IP
try:
    adresse = socket.getaddrinfo(
        ip_cible, None, socket.AF_UNSPEC, socket.SOCK_STREAM
    )
    famille = adresse[0][0]

    if famille == socket.AF_INET:
        version = "IPv4"
    elif famille == socket.AF_INET6:
        version = "IPv6"
    else:
        raise ValueError

except (socket.gaierror, ValueError):
    print(ROUGE + "[!] Adresse IP invalide !" + RESET)
    sys.exit()

# 4) Définir les ports
port_debut = 1
port_fin = 1024

print(BLEU + f"\n[*] Type IP : {version}" + RESET)
print(BLEU + f"[*] Cible : {ip_cible}" + RESET)
print(BLEU + f"[*] Ports : {port_debut} - {port_fin}" + RESET)
print(CYAN + "-" * 55 + RESET)

ouverts = []

# 5) Scanner les ports
for port in range(port_debut, port_fin + 1):

    client = socket.socket(famille, socket.SOCK_STREAM)
    client.settimeout(0.5)

    if famille == socket.AF_INET:
        cible = (ip_cible, port)
    else:
        cible = (ip_cible, port, 0, 0)

    try:
        resultat = client.connect_ex(cible)

        if resultat == 0:
            nom_service = services.get(port, "Inconnu")

            print(
                VERT + f"[OUVERT] Port {port:<5} | "
                f"Service : {nom_service}" + RESET
            )

            ouverts.append((port, nom_service))

    except OSError:
        pass

    finally:
        client.close()

# 6) Bilan
print(CYAN + "\n" + "=" * 55 + RESET)
print(GRAS + JAUNE + "[*] Analyse terminée !" + RESET)

print(VERT + f"[+] Nombre de ports ouverts : {len(ouverts)}" + RESET)

if ouverts:
    print(CYAN + "\n[+] Services détectés :" + RESET)

    for port, service in ouverts:
        print(VERT + f"Port {port} --> {service}" + RESET)
else:
    print(ROUGE + "[-] Aucun port ouvert détecté." + RESET)

print(CYAN + "=" * 55 + RESET)