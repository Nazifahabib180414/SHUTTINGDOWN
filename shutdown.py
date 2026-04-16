def shutdown(command):
    if command == "Yes":
        print("Shutting down")
    elif command == "No":
        print("Abort shutdown")
    else:
        print("Sorry")

# taking input from user
user_input = input("Do you want to shut down? (Yes/No): ")
shutdown(user_input)
