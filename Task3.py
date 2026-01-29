'''# Implement Circular Queue
You script should contain four functions
1. Front: Get the front item from queue.
2. Rear: Get the last item from queue.
3. enqueue(value)
4. dequeue()
User will be given choice to perform action from above four.
Script should be kept running until user chooses to exit.'''

def circular_queue(s):
    global size
    size=s
    print("Enter 0. for exit\n1. for enqueue\n2. dequeue\n3. getfront\n4. getrear\n5. View queue")
    while True:
        choice = int(input("Enter Instruction :").strip())
        if choice==0:
            print("Exitting...")
            break
            
        if choice==1:
            enqueue_item = input("Enter Item to Enqueue :")
            # print(enqueue_item)
            # print(f'Item {circular_enqueue(c_queue,enqueue_item)} Enqueued','\n')
            circular_enqueue(c_queue,enqueue_item)
            print()
            
        elif choice==2:
            circular_dequeue()
            # dequeued_element = dequeue_ele(c_queue)
            # print(f"Dequed Element :{dequeued_element if dequeued_element is not None else "Nothing to Dequeue"} \n")
            print()
            
            
        elif choice==3:
            # print(f"Element at Front of Queue:{peek_ele(c_queue)}\n")
            circular_getfront()
            print()

        elif choice==4:
            # print(f"Element at Front of Queue:{peek_ele(c_queue)}\n")
            circular_getrear()
            print()
            
            
        elif choice==5:
            print_c_queue()
            print()
            
        else:
            print("Invalid Instruction.\nPls Enter Valid Instruction:")
            print()
            


def circular_enqueue(queue,ele):
    global front, rear, c_queue, size
    if rear==-1:
        front=rear=0
        c_queue[rear]=ele
        print(f"Element {ele} Enqueued")
    elif (rear+1)%size!=front:
        rear=(rear+1)%size
        c_queue[rear]=ele
        print(f"Element {ele} Enqueued")
    else:
        print("Queue Overflow")

def circular_dequeue():
    '''Dequeue the front element from queue and assign next index to front if  queue is not empty'''
    global front, rear, c_queue, size
    if front==-1:
        print("Queue Underflow")
    else :
        dequed_ele =  c_queue[front]
        c_queue[front]=None
        if front==rear:
            front=rear=-1
        else :
            front = (front+1)%size
        # del c_queue[front]
        print(f"Element {dequed_ele} Dequeued")

def circular_getfront():
    '''Fetch the front element from queue'''
    global front, rear, c_queue, size
    if front==-1:
        print("Queue Underflow")
    else :        
        print(f"Element {c_queue[front]} at Front")

def circular_getrear():
    '''Fetch the rear element from queue'''
    global front, rear, c_queue, size
    if rear==-1:
        print("Queue Underflow")
    else :        
        print(f"Element {c_queue[rear]} at Rear")
        
def print_c_queue():
    '''prints the queue from front to rear'''
    global front, rear, c_queue, size
    # print(front,rear)
    if front==-1:
        print("Queue Underflow")
    else :        
        index = front
        print(c_queue[index],end=" ")
        index=(index+1)%size
        while index!=((rear+1)%size):
            print(c_queue[index],end=" ")
            index=(index+1)%size
            

front=rear=-1
size = int(input("Enter Size Of Circular Queue"))
c_queue=[None]*size

circular_queue(size)