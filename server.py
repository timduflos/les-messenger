import json
from model import User, Channel, Message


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
