# llms-robots-txt-generator-lite

Lightweight, zero-dependency Python utility to generate valid `llms.txt` index files and AI-crawler-aware `robots.txt` rules (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`) for websites and documentation portals.

> **Prefer a visual browser generator with presets & instant file export?**  
> Try the full interactive tool on **[AIANDIA llms.txt & robots.txt Generator](https://www.aiandia.com/en/applications/generateur-llms-robots-ia/)**.

## Features

- Generates clean, Markdown-compliant `llms.txt` files with site title, summary blockquote, and categorized canonical links.
- Builds `robots.txt` directives allowing or blocking major AI training and search bots independently.
- Zero external dependencies (standard Python library only).

## Quick Start

    from llms_robots_gen import generate_llms_txt, generate_robots_txt

    llms_content = generate_llms_txt(
        site_name="AIANDIA",
        summary="Independent AI observatory, GEO standards, and free client-side web utilities.",
        sections={
            "Core Tools": [
                ("GEO Citability Auditor", "https://www.aiandia.com/en/applications/auditeur-citabilite-geo/", "Check content extractability for AI answer engines"),
                ("Local AI VRAM Calculator", "https://www.aiandia.com/en/applications/calculateur-vram-ia-locale/", "Estimate GPU VRAM for Ollama and GGUF models"),
            ]
        },
    )

    robots_content = generate_robots_txt(
        sitemap_url="https://www.aiandia.com/sitemap.xml",
        allow_ai_search=True,
        allow_ai_training=False,
    )

    print(llms_content)
    print(robots_content)

## Full Web Utility & More AI Tools

- **Interactive llms.txt & robots.txt Generator:** https://www.aiandia.com/en/applications/generateur-llms-robots-ia/
- **AIANDIA Web Utilities & Research:** https://www.aiandia.com/en/

## License

MIT License — This standalone CLI/library snippet is open-source. The full web application and user interface remain proprietary to AIANDIA.
