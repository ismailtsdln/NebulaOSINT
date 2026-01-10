# NebulaOSINT Usage Examples

This document provides practical examples of using NebulaOSINT with the expanded 223+ platform database.

---

## 🎯 Basic Usage

### Simple Username Search

Search for a username across all 223 platforms:

```bash
python -m nebula.cli.main johndoe
```

This will check "johndoe" across:
- 30 social media platforms
- 18 coding platforms
- 18 gaming platforms
- And 157 more sites!

---

## 🔍 Advanced Search Examples

### 1. Social Media Investigation

```bash
# Basic search
python -m nebula.cli.main suspect_username

# With longer timeout for slow connections
python -m nebula.cli.main suspect_username --timeout 15

# Export to CSV for analysis
python -m nebula.cli.main suspect_username --csv social_media_report.csv
```

**Covers 30+ platforms including:**
- Mainstream: Twitter, Instagram, Facebook, TikTok, Reddit
- Regional: VK, Weibo, Douban, Xiaohongshu
- Alternative: Mastodon, Bluesky, Diaspora, Gab, Gettr
- Messaging: Telegram, WhatsApp, Line, Viber, Kik

---

### 2. Developer/Tech Professional Profiling

```bash
# Search developer username
python -m nebula.cli.main techdev123 --json developer_profile.json

# With fuzzy search for variations
python -m nebula.cli.main techdev123 --fuzzy --json dev_results.json
```

**Covers 18+ coding platforms:**
- Code Hosting: GitHub, GitLab, Bitbucket
- Competitive: CodeForces, CodeChef, AtCoder, TopCoder, LeetCode
- Learning: HackerRank, Exercism
- Showcase: CodePen, JSFiddle, Glitch, Observable, Replit
- Data Science: Kaggle
- Community: Dev.to

**Plus 15+ professional networks:**
- LinkedIn, Medium, ProductHunt, AngelList
- Academic: ResearchGate, Academia, ORCID
- Startup: Crunchbase, Wellfound, Polywork, Contra

---

### 3. Gaming Community Investigation

```bash
# Search gamer tag
python -m nebula.cli.main ProGamer2024 --html gaming_report.html
```

**Covers 18+ gaming platforms:**
- Major Platforms: Steam, Xbox Live, PlayStation Network
- PC Gaming: Epic Games, Roblox, Itch.io
- Competitive: Chess.com, Lichess, Osu!
- Retro/Indie: Newgrounds, Kongregate, Armor Games
- Trackers: Fortnite Tracker, Minecraft (NameMC)
- Esports: Smite Guru, Paladins Guru, Game Jolt

---

### 4. Content Creator Analysis

```bash
# Search creator username
python -m nebula.cli.main creativecreator --timeout 20 --csv creator_platforms.csv
```

**Covers 40+ content platforms:**

**Video (12 sites):**
- YouTube, Vimeo, Twitch, Kick
- Alternative: Rumble, Bitchute, DTube, Trovo

**Music (12 sites):**
- Spotify, SoundCloud, Bandcamp
- Apple Music, Deezer, Tidal, Last.fm

**Photography (7 sites):**
- Flickr, 500px, Unsplash, VSCO, EyeEm

**Art (8 sites):**
- DeviantArt, ArtStation, Pixiv, CGSociety, Sketchfab

**Monetization (8 sites):**
- Patreon, Ko-fi, BuyMeACoffee
- OnlyFans, Fansly, Substack, Gumroad

---

### 5. Cryptocurrency Investigation

```bash
# Search crypto username/wallet
python -m nebula.cli.main cryptouser --json crypto_presence.json
```

**Covers 10+ blockchain platforms:**
- Exchanges: CoinBase, Binance
- NFT Marketplaces: OpenSea, Rarible, Foundation, SuperRare
- Platforms: KnownOrigin, Nifty Gateway
- Tools: Etherscan, Mirror.xyz

---

### 6. Freelancer Verification

```bash
# Search freelancer username
python -m nebula.cli.main freelancer_name --csv freelance_profiles.csv
```

**Covers 6+ freelance platforms:**
- Major: Fiverr, Upwork, Freelancer
- Specialized: Guru, PeoplePerHour, Toptal

**Plus professional networks:**
- LinkedIn, Behance, Dribbble
- Portfolio: Medium, Contra, Polywork

---

### 7. Dating Profile Discovery

```bash
# Search dating profile username
python -m nebula.cli.main dateuser123 --timeout 15
```

**Covers 8+ dating platforms:**
- Match, OKCupid, Plenty of Fish
- Badoo, Hinge, Bumble
- Coffee Meets Bagel, eHarmony

---

### 8. Travel & Lifestyle Investigation

```bash
# Search traveler username
python -m nebula.cli.main worldtraveler --html travel_footprint.html
```

**Travel (8 sites):**
- TripAdvisor, Airbnb, Couchsurfing
- Atlas Obscura, Booking.com, Hostelworld
- Lonely Planet, Foursquare

**Fitness (7 sites):**
- Strava, MyFitnessPal, Fitbit
- MapMyRun, Nike Run Club, Garmin Connect, Peloton

---

### 9. Academic Research

```bash
# Search researcher username
python -m nebula.cli.main dr_researcher --json academic_profile.json
```

**Covers academic platforms:**
- ResearchGate, Academia, ORCID
- Google Scholar (via professional networks)

**Education (8 sites):**
- Coursera, Udemy, Khan Academy
- edX, Skillshare, Udacity, Duolingo, Memrise

---

### 10. E-commerce & Marketplace Investigation

```bash
# Search seller username
python -m nebula.cli.main seller123 --csv marketplace_presence.csv
```

**Covers 8+ e-commerce platforms:**
- Major: Etsy, eBay
- Fashion: Poshmark, Depop, Vinted, Grailed
- General: Mercari
- Music: Reverb

---

## 🔒 Security Research Examples

### Penetration Tester Profile

```bash
python -m nebula.cli.main whitehathacker --json security_profile.json
```

**Covers 8+ security platforms:**
- Bug Bounty: HackerOne, Bugcrowd
- CTF/Training: TryHackMe, HackTheBox, Root-Me
- Challenges: Vulnhub, PentesterLab
- Identity: Keybase

---

## 🌍 International Investigation

### Multi-Regional Search

```bash
# Search across global platforms
python -m nebula.cli.main global_user --timeout 25 --html international_report.html
```

**Regional coverage includes:**

**China:**
- Weibo, Douban, Xiaohongshu

**Russia:**
- VK, Odnoklassniki

**Japan:**
- Pixiv, Line

**Europe:**
- Xing (Germany)

**Alternative Networks:**
- Mastodon, Diaspora, Bluesky

---

## 📊 Export Format Examples

### CSV Export
```bash
python -m nebula.cli.main username --csv results.csv
```

Perfect for:
- Spreadsheet analysis
- Data processing
- Quick filtering
- Pivot tables

### JSON Export
```bash
python -m nebula.cli.main username --json results.json
```

Perfect for:
- API integration
- Automated processing
- Database import
- Custom analysis tools

### HTML Export
```bash
python -m nebula.cli.main username --html report.html
```

Perfect for:
- Client reports
- Documentation
- Visual presentation
- Archival

---

## 🔄 Fuzzy Search Examples

### Username Variations

```bash
# Enable fuzzy search for variations
python -m nebula.cli.main john --fuzzy --csv fuzzy_results.csv
```

Will search for variations like:
- john
- john123
- john_
- john.doe
- johndoe
- And more permutations

---

## 🕵️ Complete Investigation Workflow

### Full Subject Profile

```bash
# Step 1: Initial broad search
python -m nebula.cli.main target_username --json initial_search.json

# Step 2: Fuzzy search for variations
python -m nebula.cli.main target_username --fuzzy --json fuzzy_variations.json

# Step 3: With proxy for privacy
python -m nebula.cli.main target_username --proxy http://127.0.0.1:8080 --json proxy_search.json

# Step 4: Extended timeout for thorough check
python -m nebula.cli.main target_username --timeout 30 --csv final_report.csv

# Step 5: Generate HTML report
python -m nebula.cli.main target_username --html investigation_report.html
```

---

## 🎓 Use Case Scenarios

### 1. Background Check Investigator
```bash
# Comprehensive check across all platforms
python -m nebula.cli.main candidate_name \
  --timeout 20 \
  --csv background_check.csv \
  --html report.html
```

### 2. Threat Intelligence Analyst
```bash
# Check threat actor across security and social platforms
python -m nebula.cli.main threat_actor \
  --fuzzy \
  --json threat_profile.json
```

### 3. Digital Marketing Researcher
```bash
# Analyze influencer presence
python -m nebula.cli.main influencer_name \
  --timeout 15 \
  --html influencer_analysis.html
```

### 4. HR Recruiter
```bash
# Verify candidate's professional profiles
python -m nebula.cli.main candidate_username \
  --csv candidate_verification.csv
```

### 5. Cybersecurity Investigator
```bash
# Profile security researcher
python -m nebula.cli.main security_expert \
  --json security_presence.json
```

---

## ⚡ Performance Tips

### 1. Optimize Timeout
```bash
# Fast networks
python -m nebula.cli.main username --timeout 5

# Slow networks
python -m nebula.cli.main username --timeout 30

# Default (balanced)
python -m nebula.cli.main username --timeout 10
```

### 2. Use Proxy for Large Searches
```bash
# Avoid rate limiting
python -m nebula.cli.main username \
  --proxy http://127.0.0.1:8080 \
  --timeout 15
```

### 3. Batch Processing
```bash
# Create a script for multiple usernames
for username in user1 user2 user3; do
  python -m nebula.cli.main $username --csv "${username}_results.csv"
done
```

---

## 📈 Results Interpretation

### Understanding Output

**Found Profile:**
```
✓ GitHub - https://github.com/username - FOUND
```

**Not Found:**
```
✗ Facebook - https://facebook.com/username - NOT FOUND
```

**Error/Timeout:**
```
⚠ Instagram - Error checking profile
```

### Success Metrics

- **High Match Rate (>50%)**: Active user with broad online presence
- **Medium Match Rate (20-50%)**: Selective online presence
- **Low Match Rate (<20%)**: Limited online footprint or privacy-conscious

---

## 🔐 Privacy & Ethics

### Best Practices:

1. **Legal Compliance**
   - Ensure you have authorization for investigations
   - Follow local laws and regulations
   - Respect platform terms of service

2. **Rate Limiting**
   - Use appropriate timeouts
   - Consider proxy usage for large searches
   - Avoid overwhelming target platforms

3. **Data Handling**
   - Securely store results
   - Respect privacy regulations (GDPR, CCPA, etc.)
   - Use data only for authorized purposes

---

## 🆘 Troubleshooting

### Common Issues:

**Timeout Errors:**
```bash
# Increase timeout
python -m nebula.cli.main username --timeout 30
```

**Too Many Results:**
```bash
# Export to file for analysis
python -m nebula.cli.main username --json results.json
```

**Rate Limiting:**
```bash
# Use proxy
python -m nebula.cli.main username --proxy http://proxy:8080
```

---

## 📚 Category-Specific Searches

### By Platform Type:

**Social Media Focus:**
Searches across 30 social platforms including mainstream, regional, and alternative networks.

**Professional Focus:**
Covers 15+ professional networks, 8 education platforms, and 6 freelance marketplaces.

**Creative Focus:**
Includes 12 video, 12 music, 7 photography, and 8 art platforms.

**Tech Focus:**
18 coding platforms, 8 security sites, and various developer communities.

**Lifestyle Focus:**
8 dating, 8 travel, 7 fitness, 8 e-commerce, and 7 books/writing platforms.

**Emerging Tech:**
10 crypto/blockchain platforms for Web3 investigations.

---

## 🎯 Target Audience Examples

### For Law Enforcement:
```bash
# Comprehensive subject investigation
python -m nebula.cli.main suspect_username \
  --fuzzy \
  --timeout 30 \
  --csv investigation_$(date +%Y%m%d).csv \
  --html report_$(date +%Y%m%d).html
```

### For Corporate Security:
```bash
# Employee background verification
python -m nebula.cli.main employee_username \
  --json employee_profile.json \
  --csv employee_platforms.csv
```

### For Journalists:
```bash
# Source verification
python -m nebula.cli.main source_username \
  --html source_verification.html
```

### For Private Investigators:
```bash
# Subject profile
python -m nebula.cli.main subject_username \
  --fuzzy \
  --timeout 25 \
  --csv case_evidence.csv
```

---

## 🚀 Advanced Techniques

### 1. Combining with Other Tools
```bash
# Export for analysis with other OSINT tools
python -m nebula.cli.main username --json output.json

# Process with jq
cat output.json | jq '.[] | select(.found==true)'
```

### 2. Monitoring Over Time
```bash
# Create timestamped reports
python -m nebula.cli.main username \
  --csv "reports/username_$(date +%Y%m%d_%H%M%S).csv"
```

### 3. Bulk Analysis
```bash
# Check multiple usernames
cat usernames.txt | while read username; do
  python -m nebula.cli.main "$username" --csv "results/${username}.csv"
done
```

---

## 📊 Sample Report Structure

When using `--html` export, reports include:

- **Summary Statistics**: Total platforms checked, found, not found
- **Category Breakdown**: Results by platform category
- **Detailed Results**: Each platform with URL and status
- **Timestamp**: When the search was performed
- **Username**: Subject of investigation

---

## 🎉 Conclusion

With 223+ platforms across 22 categories, NebulaOSINT provides the most comprehensive username reconnaissance available. Use these examples as starting points for your investigations!

**Remember:**
- Always operate within legal boundaries
- Respect privacy and platform terms
- Use appropriate timeouts and proxies
- Document your findings properly
- Handle data responsibly

Happy investigating! 🌌🔍