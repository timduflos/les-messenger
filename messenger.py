import json

class User:
   def __init__(self, id: int, name: str):
      self.id = id
      self.name = name

   def __repr__(self) -> str:
      return f'User(id={self.id}, name={self.name})'

class Channel:
   def __init__(self, id: int, name: str, member_ids: list):
      self.id = id
      self.name = name
      self.member_ids = member_ids

   def __repr__(self) -> str:
      return f'Channel(id={self.id}, name={self.name})'

class Message:
   def __init__(self, id: int, reception_date: str, sender_id: int, channel: int, content: str):
      self.id = id
      self.reception_date = reception_date
      self.sender_id = sender_id
      self.channel = channel
      self.content = content

   def __repr__(self) -> str:
      return f'Message(id={self.id}, content={self.content})'


class Server:
   def __init__(self, filename: str):
      self.filename = filename
      self.users: list[User] = []
      self.channels: list[Channel] = []
      self.messages: list[Message] = []

   def load(self):
      with open(self.filename) as file:
         data = json.load(file)

      for user_dict in data['users']:
         self.users.append(User(user_dict['id'], user_dict['name']))

      for channel_dict in data['channels']:
         self.channels.append(Channel(channel_dict['id'], channel_dict['name'], channel_dict['member_ids']))

      for msg_dict in data['messages']:
         self.messages.append(Message(msg_dict['id'], msg_dict['reception_date'], msg_dict['sender_id'], msg_dict['channel'], msg_dict['content']))

   def save(self):
      data = {}
      dico_user_list = []
      for user in self.users:
         dico_user_list.append({'name': user.name, 'id': user.id})
      data['users'] = dico_user_list

      dico_channel_list = []
      for channel in self.channels:
         dico_channel_list.append({'name': channel.name, 'id': channel.id, 'member_ids': channel.member_ids})
      data['channels'] = dico_channel_list

      dico_message_list = []
      for message in self.messages:
         dico_message_list.append({'reception_date': message.reception_date, 'id': message.id, 'sender_id': message.sender_id, 'channel': message.channel, 'content': message.content})
      data['messages'] = dico_message_list

      with open(self.filename, 'w') as fichier:
         json.dump(data, fichier, indent=4)

   def get_users(self) -> list[User]:
      return self.users

   def get_channels(self) -> list[Channel]:
      return self.channels

   def get_messages(self) -> list[Message]:
      return self.messages

   def add_user(self, name: str) -> User:
      newid = len(self.users) + 1
      user = User(newid, name)
      self.users.append(user)
      self.save()
      return user

   def add_channel(self, name: str, member_ids: list) -> Channel:
      newid = len(self.channels) + 1
      channel = Channel(newid, name, member_ids)
      self.channels.append(channel)
      self.save()
      return channel

   def add_message(self, sender_id: int, channel_id: int, content: str) -> Message:
      newid = len(self.messages) + 1
      message = Message(newid, 'maintenant', sender_id, channel_id, content)
      self.messages.append(message)
      self.save()
      return message

   def find_channel_by_name(self, name: str):
      for channel in self.channels:
         if channel.name == name:
            return channel
      return None


class Client:
   def __init__(self, server: Server):
      self.server = server

   def welcome_screen(self):
      print('=== Messenger ===')
      print('u. Users')
      print('g. Groupes')
      print('x. Quitter')
      print('m. Messages')
      print('s. Envoyer message')
      choice = input('Choisir une option: ')
      if choice == 'x':
         print('Au revoir!')
      elif choice == 'u':
         self.afficher_users()
      elif choice == 'g':
         self.afficher_groupes()
      elif choice == 'm':
         self.afficher_messages()
      elif choice == 's':
         self.envoyer_message()
      else:
         print('Option inconnue:', choice)
         self.welcome_screen()

   def afficher_users(self):
      for user in self.server.get_users():
         print(user)
      print('r. retour menu')
      print('a. ajouter un utilisateur')
      choice = input('Choisir une option: ')
      if choice == 'r':
         self.welcome_screen()
      elif choice == 'a':
         nom = input('nom du user: ')
         self.server.add_user(nom)
         self.welcome_screen()

   def afficher_groupes(self):
      for channel in self.server.get_channels():
         print(channel.name, channel.member_ids)
      print('r. retour menu')
      print('a. ajouter groupe')
      choice = input('Choisir une option: ')
      if choice == 'r':
         self.welcome_screen()
      elif choice == 'a':
         nom = input('nom du groupe: ')
         nb = int(input('nombre de personnes dans le groupe: '))
         member_ids = []
         for i in range(nb):
            x = int(input('id utilisateur: '))
            member_ids.append(x)
         self.server.add_channel(nom, member_ids)
         self.welcome_screen()

   def afficher_messages(self):
      for channel in self.server.get_channels():
         print(f'{channel.id}. {channel.name}')
      choice = int(input('Choisir un groupe: '))
      for message in self.server.get_messages():
         if message.channel == choice:
            print(f'[{message.reception_date}] {message.sender_id}: {message.content}')
      print('r. retour menu')
      c = input('Choisir une option: ')
      if c == 'r':
         self.welcome_screen()

   def envoyer_message(self):
      for channel in self.server.get_channels():
         print(channel.name)
      choice = input('Choisir un groupe: ')
      mess = input('tapez un message: ')
      uid = int(input('votre id: '))
      ch = self.server.find_channel_by_name(choice)
      if ch is None:
         print('groupe non trouvé')
         self.welcome_screen()
         return
      self.server.add_message(uid, ch.id, mess)
      self.welcome_screen()


SERVER_FILE_NAME = 'server.json'
server = Server(SERVER_FILE_NAME)
server.load()
client = Client(server)
client.welcome_screen()
