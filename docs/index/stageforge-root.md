# stageforge: root folder

<!-- wiki-index:start -->
Back to the [[doc/index/stageforge|repo map]].

## files

- `.gitignore` -- Lists directories and file patterns to ignore in git, including .venv, __pycache__, .env, output, node_modules, graphify-out, and task-logs.
- `README.md` -- Describes StageForge as a stub 3D blockout stage for the Forge family, with a run script and unit test instructions.
- `package.json` -- Declares the StageForge package name, version, private status, description, license, main entry, and Node.js engine requirement.
- `register.js` -- A no-op module exports an empty object, serving only as a valid registerPath entry in plugins.json without side effects.
- `requirements.txt` -- Specifies a single Python dependency: Flask version 3.0 or higher.
- `run.sh` -- A bash script that creates a virtual environment if needed, installs dependencies, and runs the StageForge Python server.
<!-- wiki-index:end -->
