import pathlib

import anthropic
from anthropic.lib import files_from_dir

# APIキーは、compose の env_file が .env から渡してくれる。
client = anthropic.Anthropic()

# Skill のフォルダ（SKILL.md が入っている）。このファイルと同じ場所にある。
SKILL_DIR = pathlib.Path(__file__).parent / "status-report-skill"

# Skill をワークスペースにアップロードする。1回だけ実行すればよい。
skill = client.skills.create(
    display_name="Status Report Generator",
    files=files_from_dir(str(SKILL_DIR)),
)

# 表示された ID を .env の SKILL_ID に書く。use_skill.py が使う。
print(skill.id)
