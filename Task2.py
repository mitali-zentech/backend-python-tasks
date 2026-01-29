"""# Implement Queue
You script should contain three functions
1. enqueue
2. dequeue
3. peek
User will be given choice to perform action from above three.
Script should be kept running until user chooses to exit."""

def enqueue_ele(queue,item):
    '''Enqueue the rear element from queue with list.append() method'''
    queue.append(item)
    return queue[-1]

def dequeue_ele(queue):
    '''Dequeue the front element from queue with del'''
    if len(queue)==0:
        # print('Empty Queue')
        return
    return_ele = queue[0]
    del queue[0]
    return return_ele

def peek_ele(queue):
    '''Fetch the front element from queue'''
    if len(queue)==0:
        print('Empty Queue')
        return
    return queue[0]

def print_queue(queue):
    '''prints the whole queue'''
    for i in queue:
        print(i,end=' ')

def queue():
    '''Main method to get user choices.'''
    queue =list()
    
    while True:
        choice = input("Enter Instruction :").strip().lower()
        if choice=='exit':
            print("Exitting...")
            break
            
        if choice=='enqueue':
            enqueue_item = input("Enter Item to Enqueue :")
            print(enqueue_item)
            print(f'Item {enqueue_ele(queue,enqueue_item)} Enqueued','\n')
            
        elif choice=='dequeue':
            dequeued_element = dequeue_ele(queue)
            print(f"Dequed Element :{dequeued_element if dequeued_element is not None else "Nothing to Dequeue"} \n")
            
        elif choice=='peek':
            print(f"Element at Front of Queue:{peek_ele(queue)}\n")
            
        elif choice=='view':
            print_queue(queue)
        else:
            print("Invalid Instruction.\nPls Enter Valid Instruction:")

queue()