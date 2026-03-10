from pyscript import document

def CreateAccount(event):
    username = document.getElementById("username").value.strip()
    password = document.getElementById("password").value.strip()

    if username == "" or password == "":
        document.getElementById("result").innerText = "Please fill out all fields."

    elif len(username) < 7:
        document.getElementById("result").innerText = "Username must contain at least 7 characters."

    elif len(password) < 10:
        document.getElementById("result").innerText = "Password must be at least 10 characters long."

    else:
        has_letter = False
        has_number = False

        for i in password:
            if (i >= 'a' and i <= 'z') or (i >= 'A' and i <= 'Z'):
                has_letter = True
            if i >= '0' and i <= '9':
                has_number = True

        if not has_letter:
            document.getElementById("result").innerText = "Password must contain at least one letter."
        elif not has_number:
            document.getElementById("result").innerText = "Password must contain at least one number."
        else:
            document.getElementById("result").innerText = "Account successfully created!"