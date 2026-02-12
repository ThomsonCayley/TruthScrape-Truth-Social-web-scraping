import requests
from bs4 import BeautifulSoup
import pandas as pd

# Define search terms
search_terms = ["Trudeau", "Canada", "Canadian", "Arctic", "Fentanyl", "51st State", "Mark Carney"]

# Headers to mimic a real browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36",
    "Referer": "https://trumpstruth.org/search"
}

# Dictionary to store posts with matched keywords
posts_dict = {}

# Loop through each search term
for term in search_terms:
    print(f"Searching for: {term}")
    
    # Define search query parameters
    search_url = "https://trumpstruth.org/search"
    params = {
        "query": term,
        "start_date": "2025-01-20",
        "end_date": "",
        "sort": "relevance",
        "per_page": "50"
    }

    # Send the GET request for search results
    response = requests.get(search_url, params=params, headers=headers)

    # Check if request was successful
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all search results
        results = soup.find_all("div", class_="search-result")

        for result in results:
            # Extract the post URL (data-status-url)
            status_url = result.get("data-status-url", "No URL")

            # Extract the timestamp (corrected)
            timestamp_tag = result.find("div", class_="status-info__meta")
            timestamp = "No Timestamp"
            if timestamp_tag:
                timestamp_links = timestamp_tag.find_all("a")  # Get all <a> elements
                if len(timestamp_links) > 1:
                    timestamp = timestamp_links[-1].text.strip()  # The last <a> contains the timestamp

            # Extract snippet preview
            snippet_tag = result.find("div", class_="snippet-card_title")
            snippet = snippet_tag.text.strip() if snippet_tag else "No Snippet"

            # Initialize post details
            post_content = "Full content not found"
            original_post = "No External Link"
            video_url = "No Video"
            transcript = "No Transcript"

            # Step 2: Visit the full post page
            if status_url != "No URL":
                post_response = requests.get(status_url, headers=headers)
                if post_response.status_code == 200:
                    post_soup = BeautifulSoup(post_response.text, "html.parser")

                    # Extract full post content
                    post_content_tag = post_soup.find("div", class_="status__content")
                    post_content = post_content_tag.text.strip() if post_content_tag else "Full content not found"

                    # Extract original post link
                    original_post_tag = post_soup.find("a", class_="status__external-link")
                    original_post = original_post_tag["href"] if original_post_tag else "No External Link"

                    # Extract video attachment
                    video_tag = post_soup.find("video")
                    video_url = video_tag["src"] if video_tag else "No Video"

                    # Extract transcript if available
                    transcript_tag = post_soup.find("div", class_="status-details-attachment__text")
                    transcript = transcript_tag.text.strip() if transcript_tag else "No Transcript"

            # If "Full Post Content" is missing, replace it with "Transcript" if available
            if (post_content == "Full content not found" or not post_content) and transcript != "No Transcript":
                post_content = f"Transcript: {transcript}"

            # Combine snippet and content for validation
            combined_text = f"{snippet} {post_content}".lower()

            # Check which search terms actually appear
            matched_keywords = {kw for kw in search_terms if kw.lower() in combined_text}

            # If none of the search terms are present, skip the post
            if not matched_keywords:
                print(f"Skipping false match for '{term}': {status_url}")
                continue

            # Check if post URL is already in the dictionary
            if status_url in posts_dict:
                # Update existing entry with any new matched keywords
                posts_dict[status_url]["Keywords Matched"].update(matched_keywords)
            else:
                # If new post, add it to the dictionary
                posts_dict[status_url] = {
                    "Timestamp": timestamp,
                    "Snippet": snippet,
                    "Full Post URL": status_url,
                    "Full Post Content": post_content,
                    "Original Truth Social Post": original_post,
                    "Attached Video": video_url,
                    "Transcript": transcript,
                    "Keywords Matched": matched_keywords
                }

# Convert dictionary to DataFrame
df = pd.DataFrame.from_dict(posts_dict, orient="index")

# Convert the "Keywords Matched" set into a comma-separated string
if not df.empty:
    df["Keywords Matched"] = df["Keywords Matched"].apply(lambda x: ", ".join(sorted(x)))
    # Sort by timestamp (most recent first)
    df = df.sort_values(by="Timestamp", ascending=False)

# Save to Excel file
file_path = 'change_this_to_your_desired_directory/'  # Update this to your desired directory
output_path = f"{file_path}{'trumpstruth_posts.xlsx'}"
df.to_excel(output_path, index=False, engine="openpyxl")

print(f"Data saved to '{output_path}' successfully!")