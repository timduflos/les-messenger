from datetime import datetime
import json
import requests

def max(L):
   m = L[0]
   for l in L:
      if l>m:
         m=l 
   return m

class Users:
   def __init__(self, id:int, name: str):
      self.id = id
      self.name  = name
   def __repr__(self)-> str:
      return self.name


class Channels:
   def __init__(self, id:int, name: str):
      self.id = id
      self.name = name

class Messages:
   def __init__(self, id:int, reception_date:int, sender_id:int, channel:int, content:str):
      self.id = id
      self.reception_date = reception_date
      self.sender_id = sender_id
      self.channel = channel
      self.content = content 

class RemoteStorage:
   def __init__(self, url: str):
      self.url = url


   def get_users(self)->list[Users]:
      response = requests.get(self.url+"/users")
      mes_dictionnaires= response.json()
      listUsers:list[Users]=[]
      for dico in mes_dictionnaires:
         user_object= Users(dico['id'],dico['name'] )
         listUsers.append(user_object)
      return listUsers
   
   def create_users(self, username:str):
      repsonse = requests.post(self.url+ "/users/create",json= {'name':username}) 
      dico = repsonse.json()
      return dico['id']





class LocalStorage:
   def __init__(self, chemin:str):
      self.chemin = chemin 
      self.users:list[Users]= []
      self.ouvrirjson()

   def ouvrirjson(self):
      with open(self.chemin) as file:
         server = json.load(file)
         self.users=[]
         for user_dict in server['users']:
            user_object= Users(user_dict['id'],user_dict['name'] )
            self.users.append(user_object)
         


   def sauvegarderjson(self):
      server2={}
      dico_user_list:list[dict]=[]
      for user in self.users:
         dico_user_list.append({'name':user.name, 'id':user.id})

      server2['users']=dico_user_list
      dico_channel_list:list[dict]=[]
      for channel in server['channels']:
         dico_channel_list.append({'name':channel.name, 'id':channel.id, 'member_ids':channel.member_ids})
      server2['channels']=dico_channel_list
      dico_message_list:list[dict]=[]
      for message in server['messages']:
         dico_message_list.append({'reception_date':message.reception_date, 'id':message.id, 'sender_id':message.sender_id, 'channel':message.channel, 'content':message.content })
      server2['messages']=dico_message_list
      with open('server.json', 'w') as fichier:
         json.dump(server2, fichier, indent=4)

   def get_users(self)->list[Users]:
     return self.users
   
   def create_users(self,username:str):
      mes_dictionnaires= self.users
      L_id =[mes_dictionnaires[i]['id'] for i in range(len(mes_dictionnaires)+1)]
      return max(L_id)+1
   



storage=LocalStorage('server.json')
storage=RemoteStorage("https://groupe5-python-mines.fr")

def save_server():
   with open('server.json') as file:
      json.dump(server, file)

def f():
   print('=== Messenger ===')
   print('u.users')
   print('G.Groupes')
   print('x. Leave')
   print('m.messages')
   print('s.sendmessage')
   choice = input('Select an option: ')
   if choice == 'x':
    print('Bye!')
   elif choice == 'u':
        afficherusers()
   elif choice == 'G':
     affichergroupe()
   elif choice == 'm':
     for i in range (len(server['messages'])):
        print(server['messages'])
        print('r.retourmenu')
        choice = input('Select an option: ')
        if choice == 'r':
         f()
   elif choice == 's':
      sendmessage()
      
   else:
        print('Unknown option:', choice)


def afficherusers():
    users= storage.get_users()
    for user in users:
        print(user.name, user.id)
    print('r.retourmenu')
    print('aj.ajouter un uttilisateur')
    choice = input('Select an option: ')
    if choice == 'r':
        f()
    elif choice == 'aj':
        username = input('nom du user')
        new_utt=storage.create_users(username)
        f()



def affichergroupe():
   for i in range (len(server['channels'])):
        print(server['channels'][i].name, server['channels'][i].member_ids)
   print('r.retourmenu')
   print('ajg.ajoutergroupe')
   choice = input('Select an option: ')
   if choice == 'r':
     f()
   elif choice == 'ajg':
      nom2=input('nom du groupe')
      newid2=len(server['channels'])+1
      server['channels'].append({'id':newid2,'name':nom2,'member_ids': []})
      nb=int(input('nombre de personnes dans le groupe'))
      for i in range(nb+1):
         x=input('id uttilisateur')
         server['channels'][-1].member_ids.append(x)
      f()

def findid(x):
    n=-1
    for i in range (len(server['channels'])):
      if server['channels'][i].name==x:
         n==server['channels'][i].id
    return n


def sendmessage():
    for i in range (len(server['channels'])):
       print(server['channels'][i]['name'])
    choice = input('Select an option: ')
    mess = input('tap a message')
    uid = input('your id')
    chid = findid(choice)
    id=len(server['messages'])+1
    server['messages'].append({"id":id,"reception_date":'choix de date',"sender_id":uid
                     ,"channel":chid
                    ,"content":mess})

    
f()


if "--help" in arguments:
   print("ce code permet d'interagir avec d'autres uttilisateurs en local ou en distantiel")



