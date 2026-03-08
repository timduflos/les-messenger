import json
import os
from server import Server


class TestServer:
    def get_test_server(self):
        # on cree un fichier json temporaire pour les tests
        data = {
            "users": [
                {"id": 1, "name": "Alice"},
                {"id": 2, "name": "Bob"}
            ],
            "channels": [
                {"id": 1, "name": "General", "member_ids": [1, 2]}
            ],
            "messages": [
                {"id": 1, "reception_date": "maintenant", "sender_id": 1, "channel": 1, "content": "Salut"}
            ]
        }
        with open('test_data.json', 'w') as f:
            json.dump(data, f)
        server = Server('test_data.json')
        server.load()
        return server

    def test_load_users(self):
        server = self.get_test_server()
        users = server.get_users()
        assert len(users) == 2
        assert users[0].name == 'Alice'
        assert users[1].name == 'Bob'
        os.remove('test_data.json')

    def test_load_channels(self):
        server = self.get_test_server()
        channels = server.get_channels()
        assert len(channels) == 1
        assert channels[0].name == 'General'
        assert channels[0].member_ids == [1, 2]
        os.remove('test_data.json')

    def test_load_messages(self):
        server = self.get_test_server()
        messages = server.get_messages()
        assert len(messages) == 1
        assert messages[0].content == 'Salut'
        os.remove('test_data.json')

    def test_add_user(self):
        server = self.get_test_server()
        server.add_user('Charlie')
        users = server.get_users()
        assert len(users) == 3
        assert users[2].name == 'Charlie'
        assert users[2].id == 3
        os.remove('test_data.json')

    def test_add_channel(self):
        server = self.get_test_server()
        server.add_channel('Random', [1])
        channels = server.get_channels()
        assert len(channels) == 2
        assert channels[1].name == 'Random'
        os.remove('test_data.json')

    def test_add_message(self):
        server = self.get_test_server()
        server.add_message(2, 1, 'Hello!')
        messages = server.get_messages()
        assert len(messages) == 2
        assert messages[1].content == 'Hello!'
        assert messages[1].sender_id == 2
        os.remove('test_data.json')

    def test_find_channel_by_name(self):
        server = self.get_test_server()
        ch = server.find_channel_by_name('General')
        assert ch is not None
        assert ch.id == 1
        os.remove('test_data.json')

    def test_find_channel_not_found(self):
        server = self.get_test_server()
        ch = server.find_channel_by_name('Nexistepas')
        assert ch is None
        os.remove('test_data.json')

    def test_save_and_reload(self):
        server = self.get_test_server()
        server.add_user('Diana')
        # on recharge pour verifier que la sauvegarde a marché
        server2 = Server('test_data.json')
        server2.load()
        assert len(server2.get_users()) == 3
        assert server2.get_users()[2].name == 'Diana'
        os.remove('test_data.json')
