import shutil
ROOT = "/home/claude/we-site"
tpl = open(f"{ROOT}/build/index.template.html", encoding="utf-8").read()
forest = open(f"{ROOT}/build/hero-forest.svg", encoding="utf-8").read()
open(f"{ROOT}/index.html", "w", encoding="utf-8").write(tpl.replace("{{FOREST}}", forest))
shutil.copy("/home/claude/latarnik-repo/docs-assets/latarnik-logo.svg", f"{ROOT}/assets/latarnik-logo.svg")
print("index.html gotowy")
