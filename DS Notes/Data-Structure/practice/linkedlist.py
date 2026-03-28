# Node class - represents each element in the linked list
class Node:
    # __init__ = constructor that runs when creating a new node
    # (self, data) -> data is the value to store in the node
    def __init__(self, data):
        # self.data = stores the value passed to the node
        self.data = data
        # self.next = stores reference to next node (initially None)
        self.next = None


# LinkedList class - contains all linked list operations
class LinkedList:
    # __init__ = constructor (initializes empty linked list)
    def __init__(self):
        # self.head = pointer to first node (None means empty list)
        self.head = None

    # is_empty = method to check if linked list has no nodes
    def is_empty(self):
        # returns True if head is None (no nodes)
        return self.head is None

    # insert_at_beginning = adds new node at the start of list
    # (self, data) -> data is the value to insert
    def insert_at_beginning(self, data):
        # new_node = create new node with given data
        new_node = Node(data)
        # new_node.next = point new node to current head
        new_node.next = self.head
        # self.head = update head to new node (now it's first)
        self.head = new_node
        print(f"Inserted {data} at the beginning.")

    # insert_at_end = adds new node at the end of list
    def insert_at_end(self, data):
        # new_node = create new node with given data
        new_node = Node(data)
        
        # if list is empty, make new node as head
        if self.is_empty():
            self.head = new_node
            print(f"Inserted {data} at the end.")
            return
        
        # traverse to last node
        # current = start from head
        current = self.head
        # while current.next is not None -> loop until last node
        while current.next is not None:
            # current = move to next node
            current = current.next
        
        # current.next = connect last node to new node
        current.next = new_node
        print(f"Inserted {data} at the end.")

    # insert_at_position = adds new node at specific position
    def insert_at_position(self, data, position):
        # position = 1 means insert at beginning
        if position == 1:
            self.insert_at_beginning(data)
            return
        
        # new_node = create new node
        new_node = Node(data)
        
        # traverse to node just before the position
        current = self.head
        # pos-2 because we need to stop at node before insertion point
        for i in range(position - 2):
            # if position is beyond list length
            if current is None:
                print("Position out of range!")
                return
            current = current.next
        
        # if position is beyond list length
        if current is None:
            print("Position out of range!")
            return
        
        # new_node.next = point new node to next node
        new_node.next = current.next
        # current.next = connect previous node to new node
        current.next = new_node
        print(f"Inserted {data} at position {position}.")

    # delete_from_beginning = removes first node
    def delete_from_beginning(self):
        # if list is empty, nothing to delete
        if self.is_empty():
            print("List is empty! Nothing to delete.")
            return
        
        # removed_data = store data of node being deleted
        removed_data = self.head.data
        # self.head = move head to next node (removes first node)
        self.head = self.head.next
        print(f"Deleted {removed_data} from the beginning.")

    # delete_from_end = removes last node
    def delete_from_end(self):
        # if list is empty, nothing to delete
        if self.is_empty():
            print("List is empty! Nothing to delete.")
            return
        
        # if only one node exists
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            print(f"Deleted {removed_data} from the end.")
            return
        
        # traverse to second-last node
        current = self.head
        while current.next.next is not None:
            current = current.next
        
        # current.next = None removes last node
        removed_data = current.next.data
        current.next = None
        print(f"Deleted {removed_data} from the end.")

    # delete_by_value = removes first node with given value
    def delete_by_value(self, value):
        # if list is empty
        if self.is_empty():
            print("List is empty! Nothing to delete.")
            return
        
        # if value is at head node
        if self.head.data == value:
            removed_data = self.head.data
            self.head = self.head.next
            print(f"Deleted {removed_data} from the list.")
            return
        
        # traverse to find the node to delete
        current = self.head
        while current.next is not None:
            # if next node has the value
            if current.next.data == value:
                removed_data = current.next.data
                # bypass the node to delete
                current.next = current.next.next
                print(f"Deleted {removed_data} from the list.")
                return
            current = current.next
        
        print(f"Value {value} not found in the list.")

    # traverse = displays all elements in the list
    def traverse(self):
        # if list is empty
        if self.is_empty():
            print("List is empty!")
            return
        
        # collect all elements in a list for display
        elements = []
        current = self.head
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        
        # display as -> value1 -> value2 -> value3 -> None
        print("Linked List: " + " -> ".join(elements) + " -> None")

    # size = returns number of nodes in list
    def size(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count


# main = function that runs the menu program
def main():
    # create empty linked list
    ll = LinkedList()

    # while True = infinite loop (keeps menu running)
    while True:
        # print menu options
        print("\n--- SINGLY LINKED LIST MENU ---")
        print("1. Insert at Beginning")
        print("2. Insert at End")
        print("3. Insert at Position")
        print("4. Delete from Beginning")
        print("5. Delete from End")
        print("6. Delete by Value")
        print("7. Traverse/Display")
        print("8. Size of List")
        print("0. Exit")

        # get user's choice
        choice = input("Enter your choice: ").strip()

        # option 1: Insert at Beginning
        if choice == "1":
            val = input("Enter value to insert: ")
            ll.insert_at_beginning(val)

        # option 2: Insert at End
        elif choice == "2":
            val = input("Enter value to insert: ")
            ll.insert_at_end(val)

        # option 3: Insert at Position
        elif choice == "3":
            val = input("Enter value to insert: ")
            pos = input("Enter position: ")
            if pos.isdigit():
                ll.insert_at_position(val, int(pos))
            else:
                print("Please enter a valid position number!")

        # option 4: Delete from Beginning
        elif choice == "4":
            ll.delete_from_beginning()

        # option 5: Delete from End
        elif choice == "5":
            ll.delete_from_end()

        # option 6: Delete by Value
        elif choice == "6":
            val = input("Enter value to delete: ")
            ll.delete_by_value(val)

        # option 7: Traverse/Display
        elif choice == "7":
            ll.traverse()

        # option 8: Size of List
        elif choice == "8":
            print("Size of Linked List:", ll.size())

        # option 0: Exit
        elif choice == "0":
            print("Exiting... Goodbye!")
            break

        # invalid choice
        else:
            print("Invalid choice. Try again.")


# run main() when file is executed directly
if __name__ == "__main__":
    main()
