from datetime import datetime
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



with open('server.json') as file:
   server = json.load(file)

   userslist = []
   for user_dict in server['users']:
      userslist.append(User(user_dict['id'], user_dict['name']))
   server['users'] = userslist

   channelslist = []
   for channel_dict in server['channels']:
      channelslist.append(Channel(channel_dict['id'], channel_dict['name'], channel_dict['member_ids']))
   server['channels'] = channelslist

   messageslist = []
   for msg_dict in server['messages']:
      messageslist.append(Message(msg_dict['id'], msg_dict['reception_date'], msg_dict['sender_id'], msg_dict['channel'], msg_dict['content']))
   server['messages'] = messageslist


def sauvegarderjson():
   server2 = {}
   dico_user_list = []
   for user in server['users']:
      dico_user_list.append({'name': user.name, 'id': user.id})
   server2['users'] = dico_user_list
   dico_channel_list = []
   for channel in server['channels']:
      dico_channel_list.append({'name': channel.name, 'id': channel.id, 'member_ids': channel.member_ids})
   server2['channels'] = dico_channel_list
   dico_message_list = []
   for message in server['messages']:
      dico_message_list.append({'reception_date': message.reception_date, 'id': message.id, 'sender_id': message.sender_id, 'channel': message.channel, 'content': message.content})
   server2['messages'] = dico_message_list
   with open('server.json', 'w') as fichier:
      json.dump(server2, fichier, indent=4)


def f():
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
        afficherusers()
   elif choice == 'g':
     affichergroupe()
   elif choice == 'm':
     for message in server['messages']:
        print(message)
     print('r. retour menu')
     choice = input('Choisir une option: ')
     if choice == 'r':
         f()
   elif choice == 's':
      sendmessage()

   else:
        print('Option inconnue:', choice)


def afficherusers():
    for user in server['users']:
        print(user)
    print('r. retour menu')
    print('a. ajouter un utilisateur')
    choice = input('Choisir une option: ')
    if choice == 'r':
        f()
    elif choice == 'a':
        nom = input('nom du user: ')
        newid = len(server['users']) + 1
        server['users'].append(User(newid, nom))
        sauvegarderjson()
        f()

def affichergroupe():
   for channel in server['channels']:
        print(channel.name, channel.member_ids)
   print('r. retour menu')
   print('a. ajouter groupe')
   choice = input('Choisir une option: ')
   if choice == 'r':
     f()
   elif choice == 'a':
      nom2 = input('nom du groupe: ')
      newid2 = len(server['channels']) + 1
      nb = int(input('nombre de personnes dans le groupe: '))
      member_ids = []
      for i in range(nb):
         x = int(input('id utilisateur: '))
         member_ids.append(x)
      server['channels'].append(Channel(newid2, nom2, member_ids))
      sauvegarderjson()
      f()

def findid(x):
    for channel in server['channels']:
      if channel.name == x:
         return channel.id
    return None


def sendmessage():
    for channel in server['channels']:
       print(channel.name)
    choice = input('Choisir un groupe: ')
    mess = input('tapez un message: ')
    uid = int(input('votre id: '))
    chid = findid(choice)
    if chid is None:
       print('groupe non trouvé')
       f()
       return
    id = len(server['messages']) + 1
    server['messages'].append(Message(id, 'maintenant', uid, chid, mess))
    sauvegarderjson()
    f()


f()
