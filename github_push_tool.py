import os
import subprocess

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, text=True, capture_output=True)
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return result.returncode == 0
    except Exception as e:
        print("Error:", e)
        return False

def main():
    print("=" * 50)
    print("             GITHUB PUSH TOOL")
    print("=" * 50)

    folder = input("Enter your project folder path: ").strip()
    repo_url = input("Enter your GitHub repository URL: ").strip()

    if not os.path.isdir(folder):
        print("Folder not found.")
        return
    if not repo_url:
        print("Repository URL cannot be empty.")
        return

    os.chdir(folder)

    print("\nInitializing Git repository...")
    run_command("git init")

    print("\nAdding project files...")
    run_command("git add .")

    print("\nCreating commit...")
    run_command('git commit -m "Initial project upload"')

    print("\nConnecting to GitHub repository...")
    run_command('git remote remove origin 2>nul')
    run_command(f'git remote add origin "{repo_url}"')

    print("\nSetting main branch...")
    run_command("git branch -M main")

    print("\nPushing project to GitHub...")
    if run_command("git push -u origin main"):
        print("\nProject pushed successfully!")
    else:
        print("\nPush was not completed. Check GitHub authentication and the repository URL.")

if __name__ == "__main__":
    main()
