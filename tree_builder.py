class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


#TEST
print("test")
test_employee = EmployeeNode("John")
print(test_employee.name)   # John
print(test_employee.left)   # None
print(test_employee.right)  # None



class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.

    '''
    def __init__(self):
        self.root = None
    def insert(self, manager_name, employee_name, side, current_node=None):
        # If this is the first call, start at the root
        if current_node is None:
            current_node = self.root

        # If we found the manager
        if current_node.name == manager_name:
            if side == "left" and current_node.left is None:
                current_node.left = EmployeeNode(employee_name)
                print(f"{employee_name} added under {manager_name} on the left.")
                return
            elif side == "right" and current_node.right is None:
                current_node.right = EmployeeNode(employee_name)
                print(f"{employee_name} added under {manager_name} on the right.")
                return
            else:
                print(f"{manager_name} already has an employee on the {side}.")
                return

        # Recursively search the left subtree
        if current_node.left:
            self.insert(manager_name, employee_name, side, current_node.left)

        # Recursively search the right subtree
        if current_node.right:
            self.insert(manager_name, employee_name, side, current_node.right)

    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root
            else:
                return  # base case

        indent = "    " * level
        print(f"- {node.name}")
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)




# Test your code here

#TEST
company_directory = TeamTree()
print(company_directory.root)  # None

print("Insert Test")
company_directory.root = EmployeeNode("John")           # Root node
company_directory.insert("John", "Jarret", "right")     # Add to the right of John
company_directory.insert("John", "Alicia", "left")      # Add to the left of John

# Check if insertion worked
print(company_directory.root.right.name)  # should print: Jarret
print(company_directory.root.left.name)   # should print: Alicia

print("Print Tree Test")
company_directory.print_tree()





# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")

# 👇 Run the CLI after tests
company_directory()

'''Design memo
for the homework, i implemented a company directory using a binare tree
The employeenode class represents each employee while also having
left and right subordinates. Team tree class manages the structure, recursive insertion and printing.
The recusrive insertion works by strating at the rood node and through the tree to find the manager specified by the user.
If the current node matches the manager's name and the target side is there, a new EmployeeNode is created.
In the case that its not the right manager, the method calls itslef recursively on the lef tand right subtrees
until it finds the correct one. 

The tree grows dinamically as new employees are added.

1 challenge of this was to ensure that the insert function correctly handled cases when a manager already had an employe on one side
2 challange was to make sure the recursion didnt fail the tree was empty. 

Trees are great for hierarchy type relations. Unlike lists or dictionaries, trees let us represent and traverse relationships.
its really good to show reports, search for employees and extend team hierarchy. 

Resources were of great help this week.
'''



