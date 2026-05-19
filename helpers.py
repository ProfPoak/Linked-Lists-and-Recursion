def sum(node):
    current = node
    if not current:
        return 0
    
    return current.data + sum(current.next)

def reverse_list(prev, current):
    if not current:
        return prev
    
    current_pointer = current.next
    current.next = prev
    return reverse_list(current, current_pointer)

def search(current, target):
    if not current:
        return False
    if target == current.data:
        return True
    
    return search(current.next, target)
