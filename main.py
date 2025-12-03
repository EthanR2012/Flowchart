# Lamp checking program based on flowchart
print("Lamp troubleshooting Helper")

# Step 1: Check if lamp is plugged in or not
plug = input("Is the lamp plugged in (yes/no)?:  ").lower()
if plug == "no":
    print("Please plug in the lamp.")
    print("Your lamp should work now.")

    # Check if the bulb is burned out
    bulb = input("Is the bulb burned out (yes/no)?: ").lower()
    if bulb == "yes":
        print("Replace the bulb")
    else:
        print("Repair the lamp")
    print("flowchart logic completed successfully")
