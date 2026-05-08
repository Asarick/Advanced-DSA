# README – DSA Assignment: Linked Lists
## Derrick Omondi
## 171407

### 1. What is the role of a class in a linked list?
A class is used as a template for constructing objects. In a linked list, we have two classes:
- Node is a class representing each individual component – it contains a `data` item and a `next` pointer. `Node` utilizes the `__init__` function to set the attributes whenever a new node is constructed.
- LinkedList class represents the list containing all the nodes – it includes a `head` pointer and functions such as `append`, `display`, and `search`. Initially, `head` is None since the list does not contain any nodes yet.

In the absence of a class, there is no proper way of encapsulating the properties and operations into a single unit. Through object-oriented programming, each class has a distinct task – storing items for Node and managing the chain for LinkedList.

#### 2.  What is the difference between a node and a linked list?
Node: The **node** represents one data element that stores one value and one pointer to point towards the next node.
Linked List: The **linked list** comprises all the nodes under one head node.

### 3. Why do we use `None` in `next`?
There are two key uses of `None`:
- It signifies the **end of the list** – where `node.next == None`, it means there are no further nodes to follow. This ensures that infinite loops of traversal are prevented.
- It acts as the **default value** of a new node that is added before connecting to anything – essentially, a node that exists independently until connected.

```python
current = node1
while current:
    print(current.data)
    current = current.next
```

### 4. How is a linked list different from a Python list?
- In Python, a list occupies contiguous memory space for storing its members, whereas a linked list requires separate nodes in memory for storing its members.
- Accessing an element through an index is quick in a Python list but not in a linked list.
- Adding and deleting items in the middle of a Python list are slower because of the possible shift operation required.
- Less memory overhead is needed for Python lists compared to linked lists, which require additional memory for link pointers.

### 5. Why is OOP useful for data structures?
OOP simplifies the construction and handling of data structures due to:
- **Encapsulation** - the implementation is hidden; the user only needs to invoke the functions such as `append()` or `search()`, not worrying about their internal implementation
- **Abstraction** - complicated pointer handling is reduced to a simple function invocation. For instance, `append(5)` conceals all the pointer handling within the `append()` function itself
- **Code Reusability** - once the class is implemented, it can be reused throughout the application without any further coding
- **Modularity** - a single responsibility per class ensures ease of coding, debugging, and maintenance