class ConnectionsManager: #Manages users and their connections in a social media context
    def __init__(self):
        self._graph = {}

    def add_user(self, username: str): #Adds a new user to the graph
        username = username.strip() #Clean username
        if not username:
            return False
        if username not in self._graph:
            self._graph[username] = set() #Initialize empty set of connections
            return True 
        return False

    def add_connection(self, user_a: str, user_b: str): #Adds a connection (edge) between two users
        user_a = user_a.strip()
        user_b = user_b.strip()
        if not user_a or not user_b: #Invalid usernames
            return False
        if user_a == user_b:
            return False
        if user_a not in self._graph: #Ensure both users exist
            self._graph[user_a] = set()
        if user_b not in self._graph:
            self._graph[user_b] = set()
        self._graph[user_a].add(user_b) #Undirected graph: add both ways
        self._graph[user_b].add(user_a)
        return True

    def view_all_users(self): #Returns a sorted list of all users
        return sorted(self._graph.keys())

    def view_all_connections(self): #Returns a sorted list of all connections (edges)
        edges = set()
        for u, nbrs in self._graph.items():
            for v in nbrs:
                a, b = sorted([u, v])
                edges.add((a, b))
        return sorted(edges)

    def display_graph(self): #Displays the graph structure
        if not self._graph:
            print("No users or connections to display.")
            return
        print("Users and their connections:")
        for user in sorted(self._graph.keys()):
            neighbors = sorted(self._graph[user])
            neighbors_str = ", ".join(neighbors) if neighbors else "(no connections)"
            print(f"- {user} -> {neighbors_str}")
        edges = self.view_all_connections()
        if edges:
            print("\nEdge list:")
            for a, b in edges:
                print(f"- {a} -- {b}")


def prompt_non_empty(label: str): #Prompt for non-empty input
    while True:
        s = input(label).strip()
        if s:
            return s
        print("Input cannot be empty.")


def main_menu(): #Main menu loop
    manager = ConnectionsManager()
    while True:
        print("\nSocial Media Manager")
        print("1) Add user")
        print("2) Add connection")
        print("3) View all users")
        print("4) View all connections")
        print("5) Display graph")
        print("6) Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            user = prompt_non_empty("Enter username: ") #Add user
            created = manager.add_user(user)
            if created:
                print("User added.")
            else:
                print("User already exists or invalid input.") #Cannot add user
        elif choice == "2":
            a = prompt_non_empty("User A: ")
            b = prompt_non_empty("User B: ")
            ok = manager.add_connection(a, b)
            if ok:
                print("Connection added.")
            else:
                print("Could not add connection (invalid users or same user).")
        elif choice == "3":
            users = manager.view_all_users()
            if not users:
                print("No users found.")
            else:
                print("Users:")
                for u in users:
                    print(f"- {u}")
        elif choice == "4": #View all connections
            edges = manager.view_all_connections()
            if not edges:
                print("No connections found.")
            else:
                print("Connections:")
                for a, b in edges:
                    print(f"- {a} -- {b}")
        elif choice == "5":
            manager.display_graph()
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()
