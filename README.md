# Reddit Data Scraper

A comprehensive Python tool for scraping and analyzing Reddit data using the PRAW (Python Reddit API Wrapper) library. This scraper helps you discover pain points, find relevant communities, and analyze engagement patterns across Reddit subreddits.

## 🚀 Features

- **Pain Point Discovery**: Search for discussions about specific problems or challenges
- **Community Discovery**: Find relevant subreddits based on keywords
- **Subreddit Analysis**: Get detailed information about subreddit demographics and activity
- **Engagement Analysis**: Analyze post scores, comments, and author activity patterns
- **Top Posts Scraping**: Extract top-performing posts from specific subreddits
- **CSV Export**: Save all scraped data in structured CSV format
- **Rate Limiting**: Built-in delays to respect Reddit's API limits

## 📋 Prerequisites

- Python 3.7 or higher
- Reddit API credentials (Client ID, Client Secret, User Agent)

## 🛠️ Installation

1. **Clone or download this repository**

   ```bash
   git clone https://github.com/Anupamti/reddit-scrapper.git
   cd reddit_scrapper
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🔑 Reddit API Setup

1. Go to [Reddit App Preferences](https://www.reddit.com/prefs/apps)
2. Click "Create App" or "Create Another App"
3. Choose "script" as the app type
4. Fill in the required fields:
   - **Name**: Your app name (e.g., "Reddit Scraper")
   - **Description**: Brief description
   - **About URL**: Can be left blank
   - **Redirect URI**: `http://localhost:8080` (required but not used)
5. Note down your **Client ID** (under the app name) and **Client Secret**
6. Create a **User Agent** string (e.g., "RedditScraper/1.0 by YourUsername")

## ⚙️ Configuration

Edit the `scrapper.py` file and update the configuration section:

```python
def main():
    # Configuration - Replace with your Reddit API credentials
    CLIENT_ID = "your_client_id_here"
    CLIENT_SECRET = "your_client_secret_here"
    USER_AGENT = "YourApp/1.0 by YourUsername"
```

## 🎯 Usage

### Basic Usage

Run the scraper with default settings:

```bash
python scrapper.py
```

### Customizing the Scraper

You can modify the following parameters in the `main()` function:

```python
# Search keywords for pain points
pain_keywords = [
    "marketing struggles",
    "business problems",
    "workflow issues",
    "productivity challenges"
]

# Target subreddits for analysis
target_subreddits = ["entrepreneur", "smallbusiness", "marketing", "startups"]

# Adjust limits (be mindful of rate limits)
limit = 20  # Posts per keyword
limit_per_keyword = 20  # Communities per keyword
```

### Using the RedditScraper Class

You can also use the scraper programmatically:

```python
from scrapper import RedditScraper

# Initialize scraper
scraper = RedditScraper(CLIENT_ID, CLIENT_SECRET, USER_AGENT)

# Search for pain points
pain_posts = scraper.search_pain_points(["marketing problems"], limit=10)

# Get subreddit info
info = scraper.get_basic_subreddit_info("entrepreneur")

# Scrape top posts
top_posts = scraper.scrape_top_posts("marketing", time_filter='week', limit=25)

# Analyze engagement
engagement = scraper.analyze_community_engagement("startups")

# Save data
scraper.save_to_csv(pain_posts, "my_data.csv")
```

## 📊 Output Files

The scraper generates several CSV files:

- **`pain_point_discussions.csv`**: Posts discussing pain points and problems
- **`subreddit_info_summary.csv`**: Basic information about analyzed subreddits
- **`engagement_analysis.csv`**: Engagement metrics for each subreddit
- **`[subreddit]_top_posts.csv`**: Top posts from each analyzed subreddit

### Data Fields

**Post Data:**

- `title`, `subreddit`, `author`, `score`, `upvote_ratio`
- `num_comments`, `created_utc`, `url`, `selftext`
- `flair`, `id`, `permalink`, `is_self`, `domain`

**Subreddit Info:**

- `name`, `title`, `description`, `subscribers`
- `created_utc`, `over18`, `url`, `active_users`
- `related_subreddits`

**Engagement Analysis:**

- `subreddit`, `total_posts_analyzed`, `avg_score`
- `avg_comments`, `max_score`, `max_comments`
- `active_authors`, `analysis_date`

## 🔧 Available Methods

### `RedditScraper` Class Methods

- **`search_pain_points(keywords, limit)`**: Search for discussions about specific problems
- **`get_basic_subreddit_info(subreddit_name)`**: Get subreddit demographics and info
- **`scrape_top_posts(subreddit_name, time_filter, limit)`**: Extract top posts
- **`find_communities_by_search(keywords, limit_per_keyword)`**: Discover relevant subreddits
- **`analyze_community_engagement(subreddit_name)`**: Analyze engagement patterns
- **`save_to_csv(data, filename)`**: Export data to CSV

### Time Filters

For `scrape_top_posts()`, available time filters:

- `'hour'`, `'day'`, `'week'`, `'month'`, `'year'`, `'all'`

## ⚠️ Important Notes

### Rate Limiting

- The scraper includes built-in delays to respect Reddit's API limits
- Be patient - scraping large amounts of data takes time
- Consider reducing limits if you encounter rate limit errors

### Reddit API Limits

- Reddit's API has rate limits (60 requests per minute for most endpoints)
- The scraper uses read-only access (no posting or voting)
- Some subreddits may be private or restricted

### Data Privacy

- This tool only accesses publicly available Reddit data
- Respect Reddit's Terms of Service and API guidelines
- Consider user privacy when analyzing and sharing data

## 🐛 Troubleshooting

### Common Issues

1. **Authentication Error**

   - Verify your Reddit API credentials
   - Ensure your app is configured as a "script" type
   - Check that your User Agent string is properly formatted

2. **Rate Limit Errors**

   - Reduce the `limit` parameters
   - Increase delays between requests
   - Wait before retrying

3. **Empty Results**

   - Check if subreddits exist and are public
   - Verify search keywords are relevant
   - Some subreddits may have restricted access

4. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Activate your virtual environment

## 📚 Dependencies

- **praw**: Python Reddit API Wrapper
- **pandas**: Data manipulation and CSV export
- **requests**: HTTP library (dependency of praw)
- **numpy**: Numerical computing (dependency of pandas)

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this scraper.

## 📄 License

This project is for educational and research purposes. Please respect Reddit's Terms of Service and API guidelines when using this tool.

## ⚖️ Disclaimer

This tool is designed for legitimate research and analysis purposes. Users are responsible for complying with Reddit's Terms of Service and applicable laws. The authors are not responsible for any misuse of this tool.

---

**Happy Scraping! 🎉**

For questions or support, please open an issue in the repository.
