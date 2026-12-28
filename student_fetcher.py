import requests

# 1. Ask the user for an ID
user_id = input("Choose a user ID (1-10): ")

# 2. Validate the input
if user_id.isdigit():

    user_id = int(user_id)

    if 1 <= user_id <= 10:

        # 3. Build the API URL
        url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

        # 4. Send the API request
        response = requests.get(url)

        print("Status:", response.status_code)

        # 5. Process the response
        if response.status_code == 200:
            user = response.json()

            print("\n--- Student Information ---")
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("City:", user["address"]["city"])

        else:
            print("User not found!")

    else:
        print("Please enter a number between 1 and 10.")

else:
    print("Please enter numbers only.")