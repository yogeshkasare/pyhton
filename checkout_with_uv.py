import subprocess
import os

# Repo URLs
framework_repo = "https://github.com/tweag/python-monorepo-example.git"
config_repo = "https://github.com/rochacbruno/learndynaconf.git"

# Workspace setup
workspace = "p13n_workspace"
framework_dir = os.path.join(workspace, "framework")
config_dir = os.path.join(workspace, "config")

def run(command, cwd=None):
    print(f"Running: {command}")
    subprocess.run(command, shell=True, check=True, cwd=cwd)

def clone_repos():
    os.makedirs(workspace, exist_ok=True)
    if not os.path.exists(framework_dir):
        run(f"git clone {framework_repo} {framework_dir}")
    else:
        print("Framework repo already cloned.")
    if not os.path.exists(config_dir):
        run(f"git clone {config_repo} {config_dir}")
    else:
        print("Config repo already cloned.")

def setup_uv_env():
    run("uv venv .venv", cwd=workspace)
    run("uv pip install dynaconf", cwd=workspace)

def main():
    clone_repos()
    setup_uv_env()
    print("Repos cloned and uv environment set up successfully.")

if __name__ == "__main__":
    main()
