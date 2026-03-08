from server import Server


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
