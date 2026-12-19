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