# 1. Define a Tree
class Node:
  def __init__(self, data):
    self.left = None
    self.right = None
    self.data = data
  # 2. Define an insert function
  def insert(self, data):
    if self.data is None:
      self.data = data
    else:
      if data < self.data:
        if self.left is None:
          self.left = Node(data)
        else:
          self.left.insert(data)
      elif data > self.data:
        if self.right is None:
          self.right = Node(data)
        else:
          self.right.insert(data)

def preOrderTraversal(node):
    if node is None:
        return
    print(node.data, end=", ")
    preOrderTraversal(node.left)
    preOrderTraversal(node.right)

def inOrderTraversal(node):
    if node is None:
        return
    inOrderTraversal(node.left)
    print(node.data, end=", ")
    inOrderTraversal(node.right)

def postOrderTraversal(node):
    if node is None:
        return
    postOrderTraversal(node.left)
    postOrderTraversal(node.right)
    print(node.data, end=", ")

if __name__ == '__main__':
  # 3. build up a tree
  root = Node('g')
  root.insert('c')
  root.insert('b')
  root.insert('a')
  root.insert('e')
  root.insert('d')
  root.insert('f')
  root.insert('i')
  root.insert('h')
  root.insert('j')
  root.insert('k')

# 4. printing all nodes PreOrder
print('printing all nodes PreOrder : ')
preOrderTraversal(root)
print()
# 5. printing all nodes InOrder
print('printing all nodes InOrder : ')
inOrderTraversal(root)
print()
# 6. printing all nodes PostOrder
print('printing all nodes PostOrder : ')
postOrderTraversal(root)
print()