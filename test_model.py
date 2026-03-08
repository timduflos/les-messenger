from model import User, Channel, Message


class TestUser:
    def test_user_repr(self):
        user = User(2, 'Alice')
        assert str(user) == 'User(id=2, name=Alice)'

    def test_user_attributes(self):
        user = User(5, 'Bob')
        assert user.id == 5
        assert user.name == 'Bob'


class TestChannel:
    def test_channel_repr(self):
        channel = Channel(1, 'General', [1, 2])
        assert str(channel) == 'Channel(id=1, name=General)'

    def test_channel_attributes(self):
        channel = Channel(3, 'Random', [10, 20, 30])
        assert channel.id == 3
        assert channel.name == 'Random'
        assert channel.member_ids == [10, 20, 30]


class TestMessage:
    def test_message_repr(self):
        msg = Message(1, '2024-01-01', 5, 3, 'Salut')
        assert str(msg) == 'Message(id=1, content=Salut)'

    def test_message_attributes(self):
        msg = Message(7, 'maintenant', 2, 1, 'hello')
        assert msg.id == 7
        assert msg.sender_id == 2
        assert msg.channel == 1
        assert msg.content == 'hello'
        assert msg.reception_date == 'maintenant'
