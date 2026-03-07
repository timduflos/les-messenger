from datetime import datetime
import json

class Users:
   def __init__(self, id:int, name: str):
      self.id = id
      self.name  = name
   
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



with open('server.json') as file:
   server = json.load(file)
   userslist=[]
   for user_dict in server['users']:
      user_object= Users(user_dict['id'],user_dict['name'] )
      userslist.append(user_object)
   server['users'] = userslist


def sauvegarderjson():
   server2={}
   dico_user_list:list[dict]=[]
   for user in server['users']:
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
    for i in range (len(server['users'])):
        print(server['users'][i])
        print(server['users'][i].name, server['users'][i].id)
    print('r.retourmenu')
    print('aj.ajouter un uttilisateur')
    choice = input('Select an option: ')
    if choice == 'r':
        f()
    elif choice == 'aj':
        nom=input('nom du user')
        newid= len(server['users'])+1
        server['users'].append({'id':newid , 'name':nom})
        save_server()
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
      save_server()
      f()

def findid(x):
    n=error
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
