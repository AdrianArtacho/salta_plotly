import os

def main(new_folder_name,
         output_folder="OUTPUT"):
    # # Define the path to the local folder "OUTPUT"
    # output_folder = "OUTPUT"

    # Check if the folder "OUTPUT" exists, if not, create it
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # # Define the name of the folder to be created within "OUTPUT"
    # new_folder_name = "testu24"

    # Construct the full path for the new folder
    new_folder_path = os.path.join(output_folder, new_folder_name)

    # Check if the folder already exists, if not, create it
    if not os.path.exists(new_folder_path):
        os.makedirs(new_folder_path)
        print(f"Folder '{new_folder_name}' created successfully within '{output_folder}'.")
    else:
        print(f"Folder '{new_folder_name}' already exists within '{output_folder}'.")


if __name__ == "__main__":
    new_folder_name = "testu27"
    main(new_folder_name,
         output_folder="OUTPUT")