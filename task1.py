import os
import shutil
import argparse
from pathlib import Path


def parse_arguments():
    """Parse command-line arguments for source and destination directories."""
    parser = argparse.ArgumentParser(
        description='Recursively copy files and organize them by extension.'
    )
    parser.add_argument(
        'source',
        type=str,
        help='Path to the source directory'
    )
    parser.add_argument(
        'destination',
        type=str,
        nargs='?',
        default='dist',
        help='Path to the destination directory (default: dist)'
    )
    return parser.parse_args()


def copy_files_recursively(source_path, dest_path):
    """
    Recursively copy files from source to destination, organizing by file extension.
    
    Args:
        source_path: Path to the source directory
        dest_path: Path to the destination directory
    """
    try:
        # Check if source path exists and is a directory
        if not os.path.exists(source_path):
            print(f"Error: Source path '{source_path}' does not exist.")
            return
        
        if not os.path.isdir(source_path):
            print(f"Error: Source path '{source_path}' is not a directory.")
            return
        
        # Create destination directory if it doesn't exist
        try:
            os.makedirs(dest_path, exist_ok=True)
            print(f"Destination directory created/verified: {dest_path}")
        except OSError as e:
            print(f"Error creating destination directory '{dest_path}': {e}")
            return
        
        # Iterate through items in the source directory
        try:
            items = os.listdir(source_path)
        except PermissionError as e:
            print(f"Permission denied when accessing '{source_path}': {e}")
            return
        except OSError as e:
            print(f"Error reading directory '{source_path}': {e}")
            return
        
        for item in items:
            item_path = os.path.join(source_path, item)
            
            try:
                # If it's a directory, recurse into it
                if os.path.isdir(item_path):
                    print(f"Entering directory: {item_path}")
                    copy_files_recursively(item_path, dest_path)
                
                # If it's a file, copy it to the appropriate subdirectory
                elif os.path.isfile(item_path):
                    copy_file_by_extension(item_path, dest_path)
                    
            except Exception as e:
                print(f"Error processing '{item_path}': {e}")
                continue
    
    except Exception as e:
        print(f"Unexpected error in copy_files_recursively: {e}")


def copy_file_by_extension(file_path, dest_base_path):
    """
    Copy a file to a subdirectory based on its extension.
    
    Args:
        file_path: Path to the source file
        dest_base_path: Base destination directory path
    """
    try:
        # Get file extension (without the dot)
        file_extension = Path(file_path).suffix[1:]  # Remove the leading dot
        
        # If no extension, use 'no_extension' as folder name
        if not file_extension:
            file_extension = 'no_extension'
        
        # Create subdirectory for this file extension
        extension_dir = os.path.join(dest_base_path, file_extension)
        
        try:
            os.makedirs(extension_dir, exist_ok=True)
        except OSError as e:
            print(f"Error creating directory '{extension_dir}': {e}")
            return
        
        # Get the file name
        file_name = os.path.basename(file_path)
        dest_file_path = os.path.join(extension_dir, file_name)
        
        # Copy the file
        try:
            shutil.copy2(file_path, dest_file_path)
            print(f"Copied: {file_path} -> {dest_file_path}")
        except PermissionError as e:
            print(f"Permission denied when copying '{file_path}': {e}")
        except shutil.SameFileError:
            print(f"Source and destination are the same file: {file_path}")
        except OSError as e:
            print(f"Error copying file '{file_path}': {e}")
    
    except Exception as e:
        print(f"Unexpected error copying file '{file_path}': {e}")


def main():
    """Main function to orchestrate the file copying process."""
    # Parse command-line arguments
    args = parse_arguments()
    
    source_dir = args.source
    dest_dir = args.destination
    
    print(f"Starting file copy operation...")
    print(f"Source directory: {source_dir}")
    print(f"Destination directory: {dest_dir}")
    print("-" * 60)
    
    # Start the recursive copy process
    copy_files_recursively(source_dir, dest_dir)
    
    print("-" * 60)
    print("File copy operation completed.")


if __name__ == "__main__":
    main()
