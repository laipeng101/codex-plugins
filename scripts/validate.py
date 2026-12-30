"""Check the catalog and install the plugins in an isolated Codex home."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_plugin(entry):
    name = entry["name"]
    require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name), f"Invalid name: {name}")
    require(entry["source"] == {"source": "local", "path": f"./plugins/{name}"},
            f"{name}: unexpected source")
    folder = ROOT / "plugins" / name
    require(not folder.is_symlink() and not any(p.is_symlink() for p in folder.rglob("*")),
            f"{name}: symlink in package")
    meta = json.loads((folder / "plugin.json").read_bytes())
    compat = json.loads((folder / ".codex-plugin/plugin.json").read_bytes())
    require(meta["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            f"{name}: expected Agent Plugins 1.0")
    require(meta["name"] == name, f"{name}: manifest name mismatch")
    version = meta["version"]
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", version),
            f"{name}: expected a stable X.Y.Z version")
    for key in ("name", "version", "description", "author", "license", "repository"):
        require(meta[key] == compat[key], f"{name}: inconsistent {key}")
    require("email" not in meta["author"], f"{name}: private author email")
    require(meta["license"] == "MIT" and (folder / "LICENSE").read_bytes() ==
            (ROOT / "LICENSE").read_bytes(), f"{name}: synchronize LICENSE")
    ui = meta["extensions"]["com.openai"]["interface"]
    require(ui == compat["interface"] and entry["category"] == ui["category"],
            f"{name}: inconsistent interface")
    for key in ("logo", "composerIcon"):
        if key in ui:
            icon = (folder / ui[key]).resolve()
            require(icon.is_relative_to(folder) and icon.is_file(), f"{name}: invalid {key}")
    require(compat["skills"] == "./skills", f"{name}: invalid skills path")
    skills = {f"{name}:{path.parent.name}" for path in folder.glob("skills/*/SKILL.md")}
    require(skills, f"{name}: no skills found")
    return version, skills


def check_discovery(codex, env, cwd, expected):
    # Ask the host to parse skill front matter and agent metadata without running a model.
    with subprocess.Popen([codex, "app-server", "--listen", "stdio://"], env=env,
                          cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          text=True, encoding="utf-8") as server:
        def request(method, params, request_id=None):
            message = {"method": method, "params": params}
            if request_id is not None:
                message["id"] = request_id
            print(json.dumps(message), file=server.stdin, flush=True)
            if request_id is None:
                return
            for line in server.stdout:
                reply = json.loads(line)
                if reply.get("id") == request_id:
                    if "error" in reply:
                        raise RuntimeError(reply["error"])
                    return reply["result"]
            raise RuntimeError(f"Codex stopped during {method}")

        try:
            request("initialize", {"clientInfo": {"name": "marketplace_check", "version": "1"},
                                   "capabilities": {"experimentalApi": True}}, 1)
            request("initialized", {})
            data = request("skills/list", {"cwds": [str(cwd)], "forceReload": True}, 2)
            loaded = [s for row in data["data"] for s in row["skills"] if s["enabled"]]
            for name, root in expected.items():
                matches = [s for s in loaded if s["name"] == name and
                           Path(s["path"]).resolve().is_relative_to(root)]
                require(len(matches) == 1, f"{name}: skill missing or loaded more than once")
                print(f"Loaded {name}")
        finally:
            server.stdin.close()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                raise


def main(home):
    catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_bytes())
    require(catalog["name"] == "laipeng101", "Changing marketplace name breaks existing installs")
    names = [p["name"] for p in catalog["plugins"]]
    folders = {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}
    require(names and len(names) == len(set(names)) and set(names) == folders,
            "Check duplicate, missing or unlisted plugins")
    plugins = {p["name"]: check_plugin(p) for p in catalog["plugins"]}
    if len(sys.argv) > 1:
        tags = {f"{name}-v{v}" for name, (v, _) in plugins.items()}
        require(len(sys.argv) == 2 and sys.argv[1] in tags,
                "Tag must match a plugin and its manifest version")

    codex = shutil.which("codex")
    require(codex, "Codex CLI is required")
    env = dict(os.environ, CODEX_HOME=str(home))
    cwd = home / "project"
    cwd.mkdir()

    def cli(*args):
        output = subprocess.check_output([codex, "plugin", *args, "--json"], cwd=cwd,
                                         env=env, timeout=90)
        return json.loads(output)

    cli("marketplace", "add", str(ROOT))
    expected = {}
    for name, (version, skills) in plugins.items():
        selector = f"{name}@{catalog['name']}"
        result = cli("add", selector)
        require(result["version"] == version, f"{selector}: installed version mismatch")
        expected.update({s: Path(result["installedPath"]).resolve() for s in skills})
        print(f"Installed {selector} {version}")
    installed = cli("list", "--marketplace", catalog["name"])["installed"]
    require({p["name"]: p["version"] for p in installed if p["installed"] and p["enabled"]}
            == {name: version for name, (version, _) in plugins.items()}, "Unexpected plugin state")
    check_discovery(codex, env, cwd, expected)


if __name__ == "__main__":
    temp = tempfile.TemporaryDirectory(prefix="codex-check-")
    try:
        main(Path(temp.name).resolve())
    finally:
        # On Windows Codex can briefly hold its home open after app-server exits.
        deadline = time.monotonic() + 5
        while True:
            try:
                temp.cleanup()
                break
            except PermissionError as error:
                if getattr(error, "winerror", None) != 32 or time.monotonic() >= deadline:
                    raise
                time.sleep(0.2)
