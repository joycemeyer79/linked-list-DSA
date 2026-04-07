#step 1: node class
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
#step2:create nodes
n1=node(4)
n2=node(6)
n3=node(8)
n4=node(2)
#step3:link nodes
n1.next=n2
n2.next=n3
n3.next=n4
#step4:define head and tail
head=n1
tail=n4
#step5: traversal(print all nodes)
temp=head
while temp:
    print(temp.data)
    temp=temp.next
#step 6:length calculation
count=0
temp=head
while temp:
    count+=1
    temp=temp.next
print("length:",count)
#step 7:print head and tell
print("head",head.data)
print("tail",tail.data)