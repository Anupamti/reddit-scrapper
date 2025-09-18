import praw
import pandas as pd
import time
import re
from datetime import datetime
from typing import List, Dict, Optional

class RedditScraper:
    def __init__(self, client_id: str, client_secret: str, user_agent: str):
        """Initialize Reddit scraper with PRAW credentials"""
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        print(f"✅ Connected to Reddit! Read-only: {self.reddit.read_only}")
        
    def search_pain_points(self, keywords: List[str], limit: int = 50) -> List[Dict]:
        """Search for pain point discussions"""
        all_posts = []
        
        for keyword in keywords:
            print(f"🔍 Searching for: '{keyword}'")
            
            try:
                for submission in self.reddit.subreddit("all").search(keyword, limit=limit):
                    post_data = {
                        'keyword_searched': keyword,
                        'title': submission.title,
                        'subreddit': str(submission.subreddit),
                        'author': str(submission.author) if submission.author else '[deleted]',
                        'score': submission.score,
                        'upvote_ratio': submission.upvote_ratio,
                        'num_comments': submission.num_comments,
                        'created_utc': datetime.fromtimestamp(submission.created_utc),
                        'url': submission.url,
                        'selftext': submission.selftext[:300] if submission.selftext else '',
                        'id': submission.id,
                        'permalink': f"https://reddit.com{submission.permalink}"
                    }
                    all_posts.append(post_data)
                    
                print(f"   Found {len([p for p in all_posts if p['keyword_searched'] == keyword])} posts")
                time.sleep(0.5)  # Rate limiting
                
            except Exception as e:
                print(f"   ❌ Error searching for '{keyword}': {e}")
                continue
                
        return all_posts
    
    def get_basic_subreddit_info(self, subreddit_name: str) -> Dict:
        """Get basic subreddit information (avoiding problematic fields)"""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            
            # Get basic info that usually works
            subreddit_info = {
                'name': subreddit.display_name,
                'title': subreddit.title,
                'description': subreddit.public_description[:200] if subreddit.public_description else '',
                'subscribers': subreddit.subscribers,
                'created_utc': datetime.fromtimestamp(subreddit.created_utc) if subreddit.created_utc else None,
                'over18': subreddit.over18,
                'url': f"https://reddit.com/r/{subreddit_name}",
                'active_users': getattr(subreddit, 'accounts_active', 'N/A')
            }
            
            # Try to get related subreddits from description
            try:
                related_subs = self.extract_related_subreddits(subreddit.description)
                subreddit_info['related_subreddits'] = related_subs[:10]  # Limit to first 10
            except:
                subreddit_info['related_subreddits'] = []
            
            return subreddit_info
            
        except Exception as e:
            print(f"   ❌ Error getting info for r/{subreddit_name}: {e}")
            return {'name': subreddit_name, 'error': str(e)}
    
    def extract_related_subreddits(self, description: str) -> List[str]:
        """Extract related subreddit names from description"""
        if not description:
            return []
            
        # Pattern to match r/subreddit or /r/subreddit
        pattern = r'/?r/([a-zA-Z0-9_]+)'
        matches = re.findall(pattern, description)
        return list(set(matches))  # Remove duplicates
    
    def scrape_top_posts(self, subreddit_name: str, time_filter: str = 'week', limit: int = 25) -> List[Dict]:
        """Scrape top posts from a subreddit"""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []
            
            for submission in subreddit.top(time_filter=time_filter, limit=limit):
                post_data = {
                    'title': submission.title,
                    'subreddit': str(submission.subreddit),
                    'author': str(submission.author) if submission.author else '[deleted]',
                    'score': submission.score,
                    'upvote_ratio': submission.upvote_ratio,
                    'num_comments': submission.num_comments,
                    'created_utc': datetime.fromtimestamp(submission.created_utc),
                    'url': submission.url,
                    'selftext': submission.selftext[:300] if submission.selftext else '',
                    'flair': submission.link_flair_text,
                    'id': submission.id,
                    'permalink': f"https://reddit.com{submission.permalink}",
                    'is_self': submission.is_self,
                    'domain': submission.domain
                }
                posts.append(post_data)
                
            return posts
            
        except Exception as e:
            print(f"   ❌ Error scraping r/{subreddit_name}: {e}")
            return []
    
    def find_communities_by_search(self, keywords: List[str], limit_per_keyword: int = 30) -> List[str]:
        """Find subreddits by searching for keywords"""
        subreddits_found = set()
        
        for keyword in keywords:
            print(f"🔍 Finding communities for: '{keyword}'")
            
            try:
                for submission in self.reddit.subreddit("all").search(keyword, limit=limit_per_keyword):
                    subreddits_found.add(str(submission.subreddit))
                    
                time.sleep(0.3)  # Rate limiting
                
            except Exception as e:
                print(f"   ❌ Error finding communities for '{keyword}': {e}")
                continue
                
        return list(subreddits_found)
    
    def analyze_community_engagement(self, subreddit_name: str) -> Dict:
        """Analyze engagement patterns in a subreddit"""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = list(subreddit.new(limit=50))  # Reduced limit for faster processing
            
            if not posts:
                return {'subreddit': subreddit_name, 'error': 'No posts found'}
            
            scores = [post.score for post in posts if post.score is not None]
            comments = [post.num_comments for post in posts if post.num_comments is not None]
            
            analysis = {
                'subreddit': subreddit_name,
                'total_posts_analyzed': len(posts),
                'avg_score': round(sum(scores) / len(scores), 2) if scores else 0,
                'avg_comments': round(sum(comments) / len(comments), 2) if comments else 0,
                'max_score': max(scores) if scores else 0,
                'max_comments': max(comments) if comments else 0,
                'active_authors': len(set(str(post.author) for post in posts if post.author)),
                'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return analysis
            
        except Exception as e:
            print(f"   ❌ Error analyzing r/{subreddit_name}: {e}")
            return {'subreddit': subreddit_name, 'error': str(e)}
    
    def save_to_csv(self, data: List[Dict], filename: str):
        """Save data to CSV file"""
        if data:
            df = pd.DataFrame(data)
            df.to_csv(filename, index=False, encoding='utf-8')
            print(f"💾 Data saved to {filename} ({len(data)} records)")
        else:
            print("❌ No data to save")

def main():
    # Configuration
    CLIENT_ID = ""
    CLIENT_SECRET = ""
    USER_AGENT = ""
    
    print("🚀 Starting Reddit Scraper...")
    
    # Initialize scraper
    scraper = RedditScraper(CLIENT_ID, CLIENT_SECRET, USER_AGENT)
    
    # Step 1: Search for pain points
    pain_keywords = [
        "marketing struggles",
        "business problems", 
        "workflow issues",
        "productivity challenges"
    ]
    
    print("\n📊 === SEARCHING FOR PAIN POINTS ===")
    pain_posts = scraper.search_pain_points(pain_keywords, limit=20)  # Reduced for speed
    if pain_posts:
        scraper.save_to_csv(pain_posts, "pain_point_discussions.csv")
    
    # Step 2: Find relevant communities
    print("\n🏘️  === FINDING COMMUNITIES ===")
    communities = scraper.find_communities_by_search(pain_keywords[:2], limit_per_keyword=20)
    print(f"📋 Found {len(communities)} unique communities: {communities[:10]}...")
    
    # Step 3: Analyze target subreddits
    target_subreddits = ["entrepreneur", "smallbusiness", "marketing", "startups"]
    
    all_subreddit_info = []
    all_engagement_data = []
    
    for subreddit_name in target_subreddits:
        print(f"\n🔍 === ANALYZING r/{subreddit_name} ===")
        
        # Get basic info
        info = scraper.get_basic_subreddit_info(subreddit_name)
        if 'error' not in info:
            print(f"   👥 Subscribers: {info.get('subscribers', 'N/A'):,}")
            print(f"   🔗 Related: {len(info.get('related_subreddits', []))} communities")
            all_subreddit_info.append(info)
        
        # Get top posts
        top_posts = scraper.scrape_top_posts(subreddit_name, time_filter='week', limit=15)
        if top_posts:
            scraper.save_to_csv(top_posts, f"{subreddit_name}_top_posts.csv")
        
        # Analyze engagement
        engagement = scraper.analyze_community_engagement(subreddit_name)
        if 'error' not in engagement:
            print(f"   📈 Avg Score: {engagement.get('avg_score', 0)}")
            print(f"   💬 Avg Comments: {engagement.get('avg_comments', 0)}")
            print(f"   👤 Active Authors: {engagement.get('active_authors', 0)}")
            all_engagement_data.append(engagement)
        
        time.sleep(1)  # Be nice to Reddit's servers
    
    # Save summary data
    if all_subreddit_info:
        scraper.save_to_csv(all_subreddit_info, "subreddit_info_summary.csv")
    
    if all_engagement_data:
        scraper.save_to_csv(all_engagement_data, "engagement_analysis.csv")
    
    print("\n✅ Scraping complete! Check the CSV files for results.")
    print(f"📂 Files created:")
    print(f"   • pain_point_discussions.csv")
    print(f"   • subreddit_info_summary.csv") 
    print(f"   • engagement_analysis.csv")
    print(f"   • [subreddit]_top_posts.csv (for each analyzed subreddit)")

if __name__ == "__main__":
    main()