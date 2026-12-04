"""
Lightweight generator for llms.txt and AI-crawler robots.txt files.
Full interactive browser version: https://www.aiandia.com/en/applications/generateur-llms-robots-ia/
"""

from typing import Dict, List, Tuple

AI_SEARCH_BOTS = ["OAI-SearchBot", "PerplexityBot", "ChatGPT-User", "Claude-SearchBot"]
AI_TRAINING_BOTS = ["GPTBot", "ClaudeBot", "Google-Extended", "CCBot", "Bytespider"]


def generate_llms_txt(
    site_name: str,
    summary: str,
    sections: Dict[str, List[Tuple[str, str, str]]],
) -> str:
    """Build a structured Markdown llms.txt file."""
    lines = [f"# {site_name.strip()}", "", f"> {summary.strip()}", ""]

    for section_title, links in sections.items():
        if not links:
            continue
        lines.append(f"## {section_title.strip()}")
        lines.append("")
        for label, url, desc in links:
            note = f": {desc.strip()}" if desc and desc.strip() else ""
            lines.append(f"- [{label.strip()}]({url.strip()}){note}")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def generate_robots_txt(
    sitemap_url: str = "",
    allow_ai_search: bool = True,
    allow_ai_training: bool = False,
) -> str:
    """Build a robots.txt separating standard search, AI search, and AI training crawlers."""
    lines = ["User-agent: *", "Allow: /", ""]

    search_rule = "Allow: /" if allow_ai_search else "Disallow: /"
    for bot in AI_SEARCH_BOTS:
        lines.extend([f"User-agent: {bot}", search_rule, ""])

    training_rule = "Allow: /" if allow_ai_training else "Disallow: /"
    for bot in AI_TRAINING_BOTS:
        lines.extend([f"User-agent: {bot}", training_rule, ""])

    if sitemap_url.strip():
        lines.append(f"Sitemap: {sitemap_url.strip()}")

    return "\n".join(lines).strip() + "\n"


if __name__ == "__main__":
    print(generate_robots_txt("https://www.aiandia.com/sitemap.xml", allow_ai_search=True, allow_ai_training=False))
