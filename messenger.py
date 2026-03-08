from server import Server
from client import Client

SERVER_FILE_NAME = 'server.json'
server = Server(SERVER_FILE_NAME)
server.load()
client = Client(server)
client.welcome_screen()
