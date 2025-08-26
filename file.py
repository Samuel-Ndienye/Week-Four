import os

def read_file(filename):
    """
    Read content from a file with comprehensive error handling
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        if not content.strip():
            print("⚠️  Warning: The file is empty.")
        
        print(f"✅ Successfully read '{filename}'")
        return content
    
    except FileNotFoundError:
        raise FileNotFoundError(f"File '{filename}' not found")
    
    except PermissionError:
        raise PermissionError(f"Permission denied for '{filename}'")
    
    except UnicodeDecodeError:
        # Try with different encoding if UTF-8 fails
        try:
            with open(filename, 'r', encoding='latin-1') as file:
                content = file.read()
            print(f"✅ Successfully read '{filename}' with alternative encoding")
            return content
        except:
            raise IOError(f"Could not read '{filename}' - encoding issue")
    
    except IOError as e:
        raise IOError(f"Error reading '{filename}': {e}")

def modify_content(content):
    """
    Modify the file content - you can customize this function
    """
    if not content:
        return content
    
    # Example modifications:
    # 1. Convert to uppercase
    modified = content.upper()
    
    # 2. Add a header
    header = "MODIFIED FILE CONTENT:\n" + "=" * 40 + "\n\n"
    modified = header + modified
    
    # 3. Add a footer
    footer = "\n\n" + "=" * 40 + "\nEND OF MODIFIED CONTENT"
    modified += footer
    
    return modified

def write_file(filename, content):
    """
    Write content to a file with error handling
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Successfully wrote to '{filename}'")
    
    except PermissionError:
        raise PermissionError(f"Permission denied to write to '{filename}'")
    
    except IOError as e:
        raise IOError(f"Error writing to '{filename}': {e}")

def get_output_filename(input_filename):
    """
    Generate a default output filename based on input filename
    """
    name, ext = os.path.splitext(input_filename)
    return f"{name}_modified{ext}"

def file_operations():
    """
    Main function that handles file reading, writing, and error handling
    """
    print("📁 File Read & Write Challenge 🖋️")
    print("=" * 50)
    
    try:
        # Ask user for input filename
        input_filename = input("Enter the name of the file to read: ").strip()
        
        if not input_filename:
            print("❌ Error: No filename provided.")
            return
        
        # Read the file with error handling
        content = read_file(input_filename)
        
        # Modify the content
        modified_content = modify_content(content)
        
        # Suggest a default output filename
        default_output = get_output_filename(input_filename)
        output_prompt = f"Enter the name for the new file (default: {default_output}): "
        
        output_filename = input(output_prompt).strip()
        if not output_filename:
            output_filename = default_output
        
        # Check if output file already exists
        if os.path.exists(output_filename):
            overwrite = input(f"⚠️  File '{output_filename}' already exists. Overwrite? (y/N): ").strip().lower()
            if overwrite != 'y':
                print("Operation cancelled.")
                return
        
        # Write the modified content to new file
        write_file(output_filename, modified_content)
        
        print(f"\n🎉 Success! Modified content written to '{output_filename}'")
        
        # Show a preview of the changes
        if content:
            print("\n📋 Preview of changes:")
            print("-" * 30)
            original_lines = content.split('\n')
            modified_lines = modified_content.split('\n')
            
            print("Original (first 2 lines):")
            for line in original_lines[:2]:
                if line.strip():
                    print(f"  {line[:50]}{'...' if len(line) > 50 else ''}")
            
            print("\nModified (first 2 lines):")
            for line in modified_lines[:2]:
                if line.strip():
                    print(f"  {line[:50]}{'...' if len(line) > 50 else ''}")
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("Please check the filename and try again.")
    
    except PermissionError as e:
        print(f"\n❌ Error: {e}")
        print("Check file permissions or try a different file.")
    
    except IOError as e:
        print(f"\n❌ I/O Error: {e}")
    
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
    
    finally:
        print("\n" + "=" * 50)
        print("Thank you for using the File Operations Program! 👋")

# Run the program
if __name__ == "__main__":
    file_operations()