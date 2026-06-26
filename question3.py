password = input()
balance = int(input())
q = int(input())

state = "unauthorized"

for _ in range(q):
    action = input().split()

    if action[0] == "login":
        if state == "unauthorized" and action[1] == password:
            state = "authorized"
            print("Success=True authorized")
        else:
            print(f"Success=False {state}")

    elif action[0] == "logout":
        if state == "authorized":
            state = "unauthorized"
            print("Success=True unauthorized")
        else:
            print("Success=False unauthorized")

    elif action[0] == "deposit":
        if state == "authorized":
            balance += int(action[1])
            print("Success=True authorized")
        else:
            print("Success=False unauthorized")

    elif action[0] == "withdraw":
        if state == "authorized":
            amt = int(action[1])
            if balance >= amt:
                balance -= amt
                print("Success=True authorized")
            else:
                print("Success=False authorized")
        else:
            print("Success=False unauthorized")

    elif action[0] == "balance":
        if state == "authorized":
            print(f"Success=True authorized {balance}")
        else:
            print("Success=False unauthorized")