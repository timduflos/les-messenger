import argparse
from server import Server
from client import Client

parser = argparse.ArgumentParser(description='Messenger')
parser.add_argument('--server-file', default='server.json', help='chemin vers le fichier json du serveur')
args = parser.parse_args()

server = Server(args.server_file)
server.load()
client = Client(server)
client.welcome_screen()
