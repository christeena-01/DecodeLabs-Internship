print("=" * 50)
print(" NEWS CATEGORY RECOGNITION SYSTEM")
print("=" * 50)

news = input("Enter a news headline: ").lower()

if "match" in news or "cricket" in news or "football" in news:
    print("\nCategory: Sports")

elif "election" in news or "government" in news or "minister" in news:
    print("\nCategory: Politics")

elif "technology" in news or "ai" in news or "software" in news:
    print("\nCategory: Technology")

elif "stock" in news or "business" in news or "market" in news:
    print("\nCategory: Business")

elif "movie" in news or "music" in news or "actor" in news:
    print("\nCategory: Entertainment")

else:
    print("\nCategory: General News")

print("\nThank you for using the News Category Recognition System!")