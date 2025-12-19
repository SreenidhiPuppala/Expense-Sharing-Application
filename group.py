class Group:
    def __init__(self, group_id, name, members):
        self.id = group_id
        self.name = name
        self.members = members  # list of User objects
