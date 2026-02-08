from ug_scraper import UGScraper

# Replace with your actual cookies from browser DevTools
cookies = {
    'SESSIONUG': 'your_session_cookie_here',
    'bbsessionhash': 'your_bb_session_here'
}

scraper = UGScraper(cookies)

# Example 1: Get all favorites
print("Your Favorites:")
print("-" * 50)

result = scraper.get_favorites()

if result['error']:
    print(f"Error: {result['error']}")
else:
    for tab in result['favorites']:
        print(f"{tab['artist']} - {tab['title']}")
        print(f"  Type: {tab['type']}")
        print(f"  URL: {tab['url']}")
        print()

# Example 2: Download a specific tab
if result['favorites']:
    first_tab_url = result['favorites'][0]['url']
    print(f"\nDownloading: {first_tab_url}")
    print("-" * 50)
    
    tab = scraper.get_tab(first_tab_url)
    
    if tab['error']:
        print(f"Error: {tab['error']}")
    else:
        print(f"Title: {tab['title']}")
        print(f"Artist: {tab['artist']}")
        print(f"\nContent preview:")
        print(tab['content'][:500])
        print("...")
