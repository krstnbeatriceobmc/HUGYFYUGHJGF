from pyscript import document

def check_intramurals(event):
    registered = document.getElementById("registered").value.strip().lower()
    medical = document.getElementById("medical").value.strip().lower()
    grade = document.getElementById("grade").value.strip()
    section = document.getElementById("section").value.strip().lower()

    if registered == "" or medical == "" or grade == "" or section == "":
        document.getElementById("result").innerText = "Please fill out all fields."
    else:
        if registered != "yes":
            document.getElementById("result").innerText = "You are not eligible. Please register online."
        elif medical != "yes":
            document.getElementById("result").innerText = "You are not eligible. Please secure a medical clearance."
        else:
            if grade == "7" and section == "emerald":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Green Hornets."
            elif grade == "7" and section == "ruby":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Yellow Tigers."
            elif grade == "8" and section == "emerald":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Red Bulldogs."
            elif grade == "8" and section == "ruby":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Blue Bears."
            elif grade == "9" and section == "emerald":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Red Bulldogs."
            elif grade == "9" and section == "ruby":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Blue Bears."
            elif grade == "10" and section == "emerald":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Green Hornets."
            elif grade == "10" and section == "ruby":
                document.getElementById("result").innerText = "Congratulations! You are eligible to join the Intramurals.\nYour team is: Yellow Tigers."
            else:
                document.getElementById("result").innerText = "Section does not match any team assignment."