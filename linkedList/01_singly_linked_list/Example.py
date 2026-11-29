class Node:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    # 1. Add a new product
    def add(self, new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

    # 2. Search for a product using Product ID
    def search(self, product_id):
        temp = self.head
        while temp is not None:
            if temp.product_id == product_id:
                print("Found:", temp.product_id, temp.name, temp.quantity, temp.price)
                return
            temp = temp.next
        print("Product not found")

    # 3. Update product quantity
    def update_quantity(self, product_id, new_qty):
        temp = self.head
        while temp is not None:
            if temp.product_id == product_id:
                temp.quantity = new_qty
                return
            temp = temp.next
        print("Product not found")

    # 4. Delete a discontinued product
    def delete(self, product_id):
        if self.head is None:
            return
        if self.head.product_id == product_id:
            self.head = self.head.next
            return
        temp = self.head
        prev = None
        while temp is not None and temp.product_id != product_id:
            prev = temp
            temp = temp.next
        if temp is None:
            print("Product not found")
            return
        prev.next = temp.next

    # 5. Display all products
    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.product_id, temp.name, temp.quantity, temp.price, "=>", end=" ")
            temp = temp.next
        print("None")

    # 6. Find the product with the highest price
    def highest_price(self):
        if self.head is None:
            return
        max_node = self.head
        temp = self.head.next
        while temp is not None:
            if temp.price > max_node.price:
                max_node = temp
            temp = temp.next
        print("Highest Price:", max_node.product_id, max_node.name, max_node.price)

    # 7. Display products whose quantity is below a specified limit
    def below_limit(self, limit):
        temp = self.head
        while temp is not None:
            if temp.quantity < limit:
                print("Low Stock:", temp.product_id, temp.name, temp.quantity)
            temp = temp.next


store = SLL()
store.add(Node(101, "Rice", 25, 320))
store.add(Node(102, "Oil", 8, 145))
store.add(Node(103, "Almonds", 15, 450))
store.add(Node(104, "Milk", 5, 60))

store.display()
store.search(103)
store.update_quantity(102, 20)
store.highest_price()
store.below_limit(10)
store.delete(104)
store.display()