# To-Do List App

# Function to add task.

# Function to view tasks.

# Function to remove task.


List = []
taskENd = input("Enter The Close to exit or perform ADD , REMOVE  , VIEW")

while taskENd != "Close":
    Task = input("Enter The task you want to perform ADD , REMOVE  , VIEW , Close")
    
    if Task == "Add":
        addTask = input("Enter The Task to add in list")
        List.append(addTask)
    

    if Task == "View":
        for x in List:
            print(x)


    if Task == "Remove":
        removeTAsk = input("Enter The Task to Remove from list")
        List.remove(removeTAsk)

 


