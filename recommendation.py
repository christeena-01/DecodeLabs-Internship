print("=" * 50)
print(" BOOK RECOMMENDATION SYSTEM")
print("=" * 50)

name = input("Enter your name: ")

interest = input(
    "\nChoose your interest:\n"
    "Science\n"
    "Technology\n"
    "History\n"
    "Fiction\n"
    "Business\n"
    "Self-help\n"
    "\nEnter your interest: "
).lower()

print("\nHello,", name)

if interest == "science":
    print("\nRecommended Books:")
    print("1. A Brief History of Time")
    print("2. Cosmos")
    print("3. The Selfish Gene")
    print("4. The Origin of Species")

elif interest == "technology":
    print("\nRecommended Books:")
    print("1. Clean Code")
    print("2. Python Crash Course")
    print("3. The Pragmatic Programmer")
    print("4. Introduction to Algorithms")

elif interest == "history":
    print("\nRecommended Books:")
    print("1. Sapiens")
    print("2. The Silk Roads")
    print("3. Guns, Germs, and Steel")
    print("4. World History")

elif interest == "fiction":
    print("\nRecommended Books:")
    print("1. Harry Potter")
    print("2. The Hobbit")
    print("3. The Alchemist")
    print("4. The Chronicles of Narnia")

elif interest == "business":
    print("\nRecommended Books:")
    print("1. Rich Dad Poor Dad")
    print("2. The Lean Startup")
    print("3. Zero to One")
    print("4. The Psychology of Money")

elif interest == "self-help":
    print("\nRecommended Books:")
    print("1. Atomic Habits")
    print("2. Think and Grow Rich")
    print("3. The Power of Positive Thinking")
    print("4. The 7 Habits of Highly Effective People")

else:
    print("\nInterest not available.")
    print("\nPopular Book Recommendations:")
    print("1. Atomic Habits")
    print("2. The Alchemist")
    print("3. Sapiens")
    print("4. Rich Dad Poor Dad")

print("\nThank you for using the Book Recommendation System!")
