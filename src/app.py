from entities import User, SuperUser


def demo_show_info():
    user1 = User('Paul McCartney', 'paul', '1234', 3)
    admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)
    user1.show_info()
    admin.show_info()


def demo_count():
    users = User.count
    admins = SuperUser.count
    print(f'Всего обычных пользователей: {users}')
    print(f'Всего супер-пользователей: {admins}')


def demo_comparison():
    user1 = User('Paul McCartney', 'paul', '1234', 3)
    user2 = User('George Harrison', 'george', '5678', 2)
    user3 = User('Richard Starkey', 'ringo', '8523', 3)
    admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)
    print(user1 < user2)
    print(admin > user3)
    print(user1 == user3)


def demo_properties():
    user1 = User('Paul McCartney', 'paul', '1234', 3)
    user2 = User('George Harrison', 'george', '5678', 2)
    user3 = User('Richard Starkey', 'ringo', '8523', 3)
    admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

    user3.name = 'Ringo Star'
    user1.password = 'Pa$$w0rd'

    print(user3.name)
    print(user2.password)
    print(user2.login)

    user2.login = 'geo'

    print(user1.grade)
    admin.grade = 10


def main():
    print("show_info")
    demo_show_info()
    print("count")
    demo_count()
    print("comparison")
    demo_comparison()
    print("properties")
    demo_properties()


if __name__ == "__main__":
    main()