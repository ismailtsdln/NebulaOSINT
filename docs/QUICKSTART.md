# NebulaOSINT Quick Start Guide 🚀

## What's New? 🎉

NebulaOSINT now supports **223 platforms** (up from 65) - a **243% increase!**

### New Categories
- 💎 Crypto & Blockchain (10 sites)
- 💕 Dating (8 sites)  
- ✈️ Travel (8 sites)
- 🖼️ Avatar & Identity (3 sites)

---

## Installation

```bash
# Clone the repository
git clone https://github.com/ismailtasdelen/NebulaOSINT.git
cd NebulaOSINT

# Install dependencies
pip install -r requirements.txt
```

---

## Basic Usage

### Simple Search
```bash
python -m nebula.cli.main username
```

### With Export
```bash
# CSV export
python -m nebula.cli.main username --csv results.csv

# JSON export
python -m nebula.cli.main username --json results.json

# HTML report
python -m nebula.cli.main username --html report.html
```

### Advanced Options
```bash
# Fuzzy search (username variations)
python -m nebula.cli.main username --fuzzy

# Custom timeout
python -m nebula.cli.main username --timeout 20

# With proxy
python -m nebula.cli.main username --proxy http://127.0.0.1:8080

# All together
python -m nebula.cli.main username --fuzzy --timeout 20 --csv output.csv
```

---

## What's Covered? 📊

### Social Media (30 sites)
Twitter, Instagram, Facebook, TikTok, Reddit, VK, Weibo, Mastodon, Bluesky, and more

### Coding (18 sites)
GitHub, GitLab, LeetCode, CodeForces, Kaggle, HackerRank, and more

### Professional (15 sites)
LinkedIn, Medium, ResearchGate, ORCID, Crunchbase, and more

### Gaming (18 sites)
Steam, Xbox, PlayStation, Chess.com, Minecraft, Fortnite Tracker, and more

### Crypto (10 sites)
OpenSea, Binance, CoinBase, Etherscan, and more

### Plus 13 More Categories!
Video, Music, Art, Security, Education, Dating, Travel, Fitness, E-commerce, Freelance, Forums, Blogging, and more

---

## Examples

### Developer Profile
```bash
python -m nebula.cli.main dev_username --json dev_profile.json
```
Checks: GitHub, GitLab, StackOverflow, LeetCode, Kaggle, and 13+ more coding sites

### Content Creator
```bash
python -m nebula.cli.main creator --csv creator_platforms.csv
```
Checks: YouTube, Twitch, Patreon, OnlyFans, Spotify, and 35+ more content platforms

### Security Researcher
```bash
python -m nebula.cli.main hacker --fuzzy
```
Checks: HackerOne, Bugcrowd, TryHackMe, HackTheBox, and more

### Comprehensive Investigation
```bash
python -m nebula.cli.main suspect \
  --fuzzy \
  --timeout 25 \
  --csv investigation.csv \
  --html report.html
```

---

## Help

```bash
python -m nebula.cli.main --help
```

---

## Documentation

- **README.md** - Full documentation
- **EXAMPLES.md** - Detailed usage examples
- **CHANGELOG.md** - What's new
- **IMPROVEMENTS.md** - Enhancement details
- **SUMMARY.md** - Project overview

---

## Platform Count by Category

| Category | Count |
|----------|-------|
| Social Media | 30 |
| Coding | 18 |
| Gaming | 18 |
| Professional | 15 |
| Video | 12 |
| Music | 12 |
| Crypto | 10 |
| Forums | 10 |
| Other | 98 |
| **TOTAL** | **223** |

---

## Tips 💡

1. **Use appropriate timeout** - Slow networks need higher values
2. **Enable fuzzy search** - Finds username variations
3. **Export results** - CSV/JSON for analysis, HTML for reports
4. **Use proxy** - For large searches to avoid rate limiting
5. **Check documentation** - See EXAMPLES.md for more scenarios

---

## Need More Platforms?

Edit `generate_sites.py` and add your platforms, then run:
```bash
python3 generate_sites.py
```

See `data/README.md` for details on adding platforms.

---

## Support

- GitHub Issues: Report bugs or request features
- Documentation: Check the docs folder
- Examples: See EXAMPLES.md

---

**NebulaOSINT - Now 3x More Powerful! 🌌**

From 65 to 223+ platforms for comprehensive OSINT investigations.

