# JongSim Clean Blog Theme

A clean, multilingual Hugo blog theme with built-in auto-translation support.  
Based on [hugo-theme-reimu](https://github.com/D-Sketon/hugo-theme-reimu) by D-Sketon (MIT License).

## Features

- **8-Language i18n**: Korean, English, Japanese, Chinese, French, Spanish, Russian, Arabic
- **Auto-Translation**: Build-time post translation via local LLM (llama-server / OpenAI-compatible API)
- **Dark/Light Mode**: Auto-detects system preference with manual toggle
- **Utterances Comments**: GitHub Issues-based commenting system (zero backend)
- **Responsive Design**: Mobile-first layout with sidebar
- **Code Highlighting**: Syntax highlighting with copy button
- **SEO Ready**: Open Graph, Twitter Cards, structured data
- **Search**: Algolia search integration (optional)
- **Typing Animation**: Animated subtitle on homepage

## Quick Start

### 1. Create a new Hugo site

```bash
hugo new site my-blog
cd my-blog
```

### 2. Copy theme

```bash
# Copy theme files (not submodule — this theme is meant to be customized)
cp -r /path/to/jongsim-clean-blog themes/reimu
```

### 3. Configure

Copy the example config files:

```bash
cp themes/reimu/_example/hugo.yaml .
mkdir -p config/_default
cp themes/reimu/_example/params.yml config/_default/params.yml
```

Edit `hugo.yaml`:
```yaml
baseURL: https://yourdomain.com/
title: "Your Blog Title"
theme: reimu
defaultContentLanguage: ko
```

### 4. Create content structure

```bash
mkdir -p content/{ko,en,ja,zh,fr,es,ru,ar}/{post,archives}
```

Each language directory needs:
- `post/_index.md` (with `draft: true`)
- `archives/_index.md` (with `type: archives`)
- `about.md`

### 5. Write posts

Create posts in `content/ko/post/`:

```bash
hugo new ko/post/my-first-post.md
```

### 6. Auto-translate

```bash
python scripts/translate_posts.py          # translate new posts only
python scripts/translate_posts.py --force  # re-translate all posts
```

Requires a running OpenAI-compatible LLM server (default: `http://localhost:8080`).

### 7. Build & Preview

```bash
hugo server              # dev preview
hugo --minify             # production build
```

## Configuration Reference

### hugo.yaml

| Key | Description | Default |
|-----|-------------|---------|
| `defaultContentLanguage` | Primary language | `ko` |
| `languages` | Language definitions with `contentDir` | See example |
| `hasCJKLanguage` | Enable CJK word count | `true` |

### config/_default/params.yml

| Section | Key Options |
|---------|-------------|
| `menu` | Navigation items (`name`, `url`, `icon`) |
| `subtitle` | Homepage subtitle with typing animation |
| `sidebar` | Position (`left`/`right`), widgets |
| `comment` | Comment system title per language |
| `utterances` | `repo`, `issue_term`, `theme` |
| `internal_theme` | Color variables (`--red-0` through `--red-6`) |
| `font` | Font family and CDN settings |

### Translation Script

Environment variables:
- `LLM_URL`: API endpoint (default: `http://localhost:8080/v1/chat/completions`)
- `LLM_MODEL`: Model name (default: `gemma-4-26b`)

## Supported Languages

| Code | Language | i18n | Auto-translate |
|------|----------|------|----------------|
| `ko` | 한국어 | ✅ | Source |
| `en` | English | ✅ | ✅ |
| `ja` | 日本語 | ✅ | ✅ |
| `zh` | 中文 | ✅ | ✅ |
| `fr` | Français | ✅ | ✅ |
| `es` | Español | ✅ | ✅ |
| `ru` | Русский | ✅ | ✅ |
| `ar` | العربية | ✅ | ✅ |

## Directory Structure

```
my-blog/
├── config/_default/
│   └── params.yml          # Theme parameters
├── content/
│   ├── ko/post/            # Korean posts (source)
│   ├── en/post/            # English (auto-translated)
│   ├── ja/post/            # Japanese (auto-translated)
│   └── .../
├── data/
│   ├── covers.yml          # Random cover images
│   └── vendor.yml          # CDN configuration
├── i18n/
│   ├── ko.yml, en.yml, ja.yml, zh.yml
│   ├── fr.yml, es.yml, ru.yml, ar.yml
├── scripts/
│   └── translate_posts.py  # Auto-translation script
├── static/
│   ├── avatar/avatar.webp  # Profile picture
│   └── images/banner.webp  # Header banner
├── themes/reimu/           # Theme source (customizable)
└── hugo.yaml               # Site configuration
```

## Credits

- Original theme: [hugo-theme-reimu](https://github.com/D-Sketon/hugo-theme-reimu) by [D-Sketon](https://github.com/D-Sketon) (MIT License)
- Auto-translation powered by local LLM via [llama.cpp](https://github.com/ggml-org/llama.cpp)

## License

MIT License — see [LICENSE](LICENSE) for details.
