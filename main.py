from linked_list import LinkedList

if __name__ == "__main__":
    """
    Use this file to create a LinkedList instance and perform operations 
    like insertion, recursion-based sum, search, and reverse.
    """

    # TODO: 1) Create a LinkedList instance
    ll = LinkedList()

    # TODO: 2) Insert some sample data using insert_at_front or insert_at_end
    ll.insert_at_front(3)
    ll.insert_at_front(2)
    ll.insert_at_front(1)
    ll.insert_at_end(4)
    
    # TODO: 3) Display the list to verify insertion
    ll.display()

    # TODO: 4) Call recursive_sum and print the result
    print(f"Sum Result: {ll.recursive_sum()}")
    

    # TODO: 5) Call recursive_search with a target and print result
    print(f"Search Result: {ll.recursive_search(6)}")
    print(f"Search Result: {ll.recursive_search(3)}")
    

    # TODO: 6) Call recursive_reverse, then display the reversed list
    ll.recursive_reverse()
    ll.display()
    


# 