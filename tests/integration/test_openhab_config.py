import re
from pathlib import Path

CONF_DIR = Path("openhab/conf")


def test_items_syntax():
    items_files = list((CONF_DIR / "items").glob("*.items"))
    assert len(items_files) > 0, "Не знайдено жодного .items файлу"

    valid_types = ("Switch", "Number", "String", "Contact", "Dimmer", "Color", "Group", "DateTime")
    for file in items_files:
        for line_num, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
            clean = line.strip()
            if not clean or clean.startswith("//"):
                continue
            assert clean.startswith(valid_types), f"Помилка типу Item у {file}:{line_num} -> {clean}"


def test_things_braces_balance():
    for file in (CONF_DIR / "things").glob("*.things"):
        content = file.read_text(encoding="utf-8")
        assert content.count("{") == content.count("}"), f"Незбалансовані дужки у {file}"
        assert "Bridge" in content or "Thing" in content, f"Відсутнє оголошення Thing у {file}"


def test_sitemap_structure():
    for file in (CONF_DIR / "sitemaps").glob("*.sitemap"):
        content = file.read_text(encoding="utf-8")
        assert re.search(r"sitemap\s+\w+\s+label=", content), f"Некоректний заголовок sitemap у {file}"
        assert content.count("{") == content.count("}"), f"Незбалансовані дужки у {file}"


def test_rules_dsl_blocks():
    for file in (CONF_DIR / "rules").glob("*.rules"):
        content = file.read_text(encoding="utf-8")
        rules_count = len(re.findall(r'rule\s+"[^"]+"', content))
        when_count = len(re.findall(r'\bwhen\b', content))
        then_count = len(re.findall(r'\bthen\b', content))
        end_count = len(re.findall(r'\bend\b', content))
        assert rules_count > 0, f"У файлі {file} немає жодного правила"
        assert rules_count == when_count == then_count == end_count, f"Порушено структуру rule/when/then/end у {file}"
