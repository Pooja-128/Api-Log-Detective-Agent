def load_logs(file_path):
    try:
        with open(file_path,"r") as file:
            content = file.read()
        return content

    except FileNotFoundError:
        print("Error: File doesn't exist.")
        return None

    except PermissionError:
        print("Error: Permission denied.")
        return None
    
    