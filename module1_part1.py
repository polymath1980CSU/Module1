# Part 1
state = {"calcVal1" :  None,
         "calcVal2" :  None,
         "input1"   : "nan",
         "input2"   : "nan",
         "output"   :    "",
         "status"   : False}

def getInputs():
    try:
        state[  "input1"] = input("Enter a number: ")
        state["calcVal1"] = float(state["input1"]) 
        state[  "input2"] = input("Enter another number: ") 
        state["calcVal2"] = float(state["input2"])
        state[  "status"] = True
    except ValueError:
        print("    Value entered does not represent an integer or float value\n    Starting Over\n")
        state["status"] = False
        
def main():
    while state["status"] == False: getInputs()
    state["output"]  = "\n"
    state["output"] += f"""   Addition Result: {state["input1"]} + {state["input2"]} = {(state["calcVal1"] + state["calcVal2"])}\n"""
    state["output"] += f"""Subtraction Result: {state["input1"]} - {state["input2"]} = {state["calcVal1"] - state["calcVal2"]}\n"""
    print(state["output"])

main()
