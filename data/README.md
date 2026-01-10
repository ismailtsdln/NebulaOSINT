# Data Directory - Platform Database

This directory contains the platform database for NebulaOSINT.

## 📁 Files

- `sites.json` - Main platform database (223+ platforms)

## 📊 Current Statistics

- **Total Platforms**: 223
- **Total Categories**: 22
- **Last Updated**: 2024

### Category Breakdown

| Category | Count | Description |
|----------|-------|-------------|
| Social Media | 30 | Social networks, messaging apps |
| Gaming | 18 | Gaming platforms, esports |
| Coding | 18 | Developer platforms, competitive programming |
| Professional | 15 | Career networks, academic platforms |
| Video | 12 | Streaming, video sharing |
| Music | 12 | Music streaming, artist platforms |
| Crypto | 10 | Blockchain, NFT marketplaces |
| Forums | 10 | Discussion boards, Q&A sites |
| Content | 8 | Creator monetization platforms |
| Security | 8 | Bug bounty, CTF platforms |
| Education | 8 | Online learning platforms |
| E-commerce | 8 | Online marketplaces |
| Dating | 8 | Dating apps and services |
| Travel | 8 | Travel planning, reviews |
| Art | 8 | Digital art platforms |
| Photography | 7 | Photo sharing, portfolios |
| Books | 7 | Reading communities, writing |
| Fitness | 7 | Activity tracking, sports |
| Blogging | 6 | Blog platforms |
| Freelance | 6 | Freelance marketplaces |
| Links | 6 | Link aggregation, bio pages |
| Avatar | 3 | Avatar services |

## 🏗️ Structure of sites.json

Each platform entry follows this structure:

```json
{
  "name": "Platform Name",
  "url": "https://platform.com/{}",
  "error_type": "status_code",
  "error_code": 404,
  "category": "category_name"
}
```

### Field Descriptions

- **name** (string): Display name of the platform
- **url** (string): URL template with `{}` as username placeholder
- **error_type** (string): Method to detect if profile doesn't exist
  - `status_code`: Check HTTP status code
  - `response_text`: Check response body (future support)
- **error_code** (integer): Expected error code when profile not found (typically 404)
- **category** (string): Platform category for organization

### Categories

Available categories:
- `coding` - Developer platforms
- `social` - Social networks
- `professional` - Professional networks
- `gaming` - Gaming platforms
- `video` - Video/streaming
- `music` - Music platforms
- `photography` - Photo sharing
- `art` - Art platforms
- `content` - Content creation
- `forum` - Forums/communities
- `security` - Security/hacking
- `education` - Learning platforms
- `books` - Reading/writing
- `fitness` - Fitness/health
- `ecommerce` - Online marketplaces
- `freelance` - Freelance work
- `blogging` - Blog platforms
- `crypto` - Cryptocurrency/blockchain
- `dating` - Dating platforms
- `travel` - Travel services
- `links` - Link aggregation
- `avatar` - Avatar services

## ➕ Adding New Platforms

### Method 1: Using the Generator Script

The easiest way to add platforms is to edit `generate_sites.py`:

1. Open `generate_sites.py`
2. Add your new platform to the appropriate category list:

```python
# Example: Adding a new social media platform
{
    "name": "NewSocialPlatform",
    "url": "https://newsocial.com/{}",
    "error_type": "status_code",
    "error_code": 404,
    "category": "social",
},
```

3. Run the generator:
```bash
python3 generate_sites.py
```

4. Verify the output shows the correct count

### Method 2: Manual Editing

1. Open `data/sites.json`
2. Add your platform entry to the array
3. Ensure proper JSON formatting (commas, brackets)
4. Validate JSON:
```bash
python3 -m json.tool data/sites.json > /dev/null && echo "Valid JSON"
```

## ✅ Platform Requirements

When adding a new platform, ensure:

1. **URL Format**: 
   - Use `{}` as the username placeholder
   - Example: `https://site.com/users/{}` or `https://{}.site.com`

2. **Uniqueness**: 
   - No duplicate platform names
   - No duplicate URLs

3. **Accessibility**:
   - Platform should be publicly accessible
   - Username profiles should be checkable without authentication

4. **Reliability**:
   - Platform should consistently return 404 for non-existent users
   - Platform should be actively maintained

## 🧪 Testing New Platforms

After adding platforms, test them:

```bash
# Test loading
python3 -c "from nebula.core.sites import SiteManager; sm = SiteManager(); print(f'Loaded {len(sm.get_sites())} sites')"

# Test with a username
python3 -m nebula.cli.main testuser --timeout 15
```

## 📝 Best Practices

### URL Templates

**Good Examples:**
```
https://github.com/{}
https://twitter.com/{}
https://{}.tumblr.com
https://www.instagram.com/{}/
```

**Avoid:**
- Hardcoded usernames: `https://site.com/user123`
- Missing placeholders: `https://site.com/users/`
- Multiple placeholders: `https://site.com/{}/{}`

### Category Selection

Choose the most appropriate category:
- If a platform fits multiple categories, choose the primary use case
- Use existing categories when possible
- Only create new categories for distinct platform types

### Error Handling

- Most platforms use HTTP 404 for non-existent profiles
- Some platforms may redirect or return 200 with error message
- Test thoroughly before adding

## 🔍 Platform Discovery

Sources for finding new platforms:
1. Similar OSINT tools (Sherlock, Maigret, WhatsMyName)
2. "Awesome Lists" on GitHub
3. Social media monitoring
4. Industry-specific platform directories
5. Regional/language-specific networks

## 📊 Quality Metrics

When evaluating platforms to add:
- **Popularity**: User base size
- **Activity**: Platform actively maintained
- **Accessibility**: Publicly searchable profiles
- **Reliability**: Consistent responses
- **Uniqueness**: Not already covered

## 🌍 Geographic Diversity

Priority regions for expansion:
- Asia: India, Southeast Asia, South Korea
- Middle East: Arabic-speaking platforms
- Latin America: Spanish/Portuguese platforms
- Africa: Emerging platforms
- Europe: Country-specific networks

## 🔄 Maintenance

### Regular Tasks

1. **Quarterly Review**: Check for dead platforms
2. **URL Updates**: Fix changed URL patterns
3. **New Additions**: Add emerging platforms
4. **Category Organization**: Refine categories as needed

### Deprecation

When a platform is no longer active:
1. Mark with comment in code
2. Consider removal after 6 months
3. Document in CHANGELOG.md

## 📞 Contributing

To suggest new platforms:
1. Open an issue on GitHub with platform details
2. Submit a pull request with the addition
3. Include platform name, URL pattern, and category
4. Test the platform before submission

## 🔒 Legal & Ethical Considerations

When adding platforms:
- Ensure public profile checking doesn't violate ToS
- Respect rate limits
- Consider privacy implications
- Document any special requirements

## 📚 Resources

- [sites.json](./sites.json) - Main database
- [generate_sites.py](../generate_sites.py) - Generator script
- [CHANGELOG.md](../CHANGELOG.md) - Version history
- [IMPROVEMENTS.md](../IMPROVEMENTS.md) - Enhancement details

---

**Last Updated**: 2024
**Total Platforms**: 223
**Maintainer**: NebulaOSINT Project