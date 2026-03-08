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
