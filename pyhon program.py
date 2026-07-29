 #1. The Math Machine (function)
def calculate_space_weight(earth_weight,planet_gravity):
    earth_gravity = 9.8
    final_weight =(earth_weight,earth_gravity)* planet_gravity
    return round(final_weight, 2)
#2.Start the infinite loop
active = True
while active == True:
    print("\n--- NEW CALCULATION ---")
    #3. Get User Input
    user_input = input("Enter your weight on Earth in kg (or type 'exit' to quit): ")
    # Check if the user wants to leave first
    if user_input.lower( ) == "exit":
        print("Goodbye, future astronomer!")
        active = FFalse # Stops the loop
    else:
            #convert weight to a decimal number
            user_weight = float(user_input)
            #4. Present Planet Choices
            print("Available Destination: Mars, Jupiter, Moon")
            choice = input("Where do you want to travel? ").lower()
            # 5. Decision Macking (conditionals)
            if choice == "mars":
               target_gravity = 3.71
            result = calculate_space_weight(user_weight, target_gravity)
            print("On Mars, you would weigh:", result, "kg!")
            elif choice == "jupiter":
                 target_gravity = 24.74
                result = calculate_space_weigh(user_weight, target_gravity)
                print("On Jupiter, you would weigh:", result, "kg!"
            elif choice == "moon":
                          target_gravity = 1.62
                          result = calculate_space_weight(user_weight, target_gravity)
                          print("On the Moon, you would weigh:", result, "kg!")
            else:
                              print("Invalid planet choice. Try again!")
