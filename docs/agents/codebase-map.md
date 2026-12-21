# Codebase Map

Where each file of stageforge is, and what it is for. Written once by the wiki index from git's file list; add or correct
rows by hand. The last column of each table, Context, holds wiki links only.

## Section 1 — root folder

| File | What it is for | Context |
|---|---|---|
| `.gitignore` | Lists directories and file patterns to ignore in git, including .venv, __pycache__, .env, output, node_modules, graphify-out, and task-logs. | [[doc/index/stageforge-root]] |
| `README.md` | Describes StageForge as a stub 3D blockout stage for the Forge family, with a run script and unit test instructions. | [[doc/index/stageforge-root]] |
| `package.json` | Declares the StageForge package name, version, private status, description, license, main entry, and Node.js engine requirement. | [[doc/index/stageforge-root]] |
| `register.js` | A no-op module exports an empty object, serving only as a valid registerPath entry in plugins.json without side effects. | [[doc/index/stageforge-root]] |
| `requirements.txt` | Specifies a single Python dependency: Flask version 3.0 or higher. | [[doc/index/stageforge-root]] |
| `run.sh` | A bash script that creates a virtual environment if needed, installs dependencies, and runs the StageForge Python server. | [[doc/index/stageforge-root]] |

## Section 2 — `Docs/`

| File | What it is for | Context |
|---|---|---|
| `Docs/BACKLOG.md` | Lists StageForge's development backlog with open tasks like spikes, viewer, API routes, exports, and later features, plus completed items. | [[doc/index/stageforge-docs]] |
| `Docs/PRODUCT_SPEC.md` | Documents the StageForge product spec, including its purpose, decisions, planned API contract, existing dependencies, and risks. | [[doc/index/stageforge-docs]] |
| `Docs/REFERENCES.md` | Lists reference projects and resources for StageForge, including CozyClay, AIMovieStudiov2, and various ComfyUI extensions, with license warnings. | [[doc/index/stageforge-docs]] |

## Section 3 — `server/`

| File | What it is for | Context |
|---|---|---|
| `server/app.py` | Implements a stub Flask backend for StageForge, serving health, config, and backlog endpoints, with planned routes returning 501 errors. | [[doc/index/stageforge-server]] |

## Section 4 — `test/`

| File | What it is for | Context |
|---|---|---|
| `test/__init__.py` | an empty file | [[doc/index/stageforge-test]] |
| `test/test_app.py` | Contains unit tests verifying the StageForge stub server's health, config, backlog, planned route 501 responses, and page serving. | [[doc/index/stageforge-test]] |

## Section 5 — `ui/`

| File | What it is for | Context |
|---|---|---|
| `ui/stageforge-tab.js` | Registers a dashboard tab renderer that ensures the StageForge server starts and embeds it as an iframe in the agent-manager UI. | [[doc/index/stageforge-ui]] |

## Section 6 — `web/`

| File | What it is for | Context |
|---|---|---|
| `web/app.js` | A JavaScript file that fetches StageForge config and backlog data from the backend and populates the corresponding HTML elements. | [[doc/index/stageforge-web]] |
| `web/index.html` | Provides the HTML structure for the StageForge stub page, including headers, cards for role, backlog, dependencies, risks, and planned routes. | [[doc/index/stageforge-web]] |
| `web/style.css` | Defines CSS variables and styles for the StageForge UI, including layout, components, and responsive design for light and dark themes. | [[doc/index/stageforge-web]] |
