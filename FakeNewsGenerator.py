import random

print("===== 🤣 Funny Fake News Headline Generator =====")

# Subjects
subjects = [
    "Anayat Rasheed",
    "Taimour Hanif",
    "Ikram Amjad",
    "Asad Dawood",
    "Osama Anjum",
    "Amir Sawati",
    "Tayyab Mamu",
    "Hamaz Jadoon"
]

# Actions
actions = [
    "ny chori ki",
    "dance kea ",
    "larai ki",
    "udhar manga",
    "joth bola",
    "ghussa aya",
    "khafa ho gya",
    "shadi ki"
]

# Places or things
places_or_things = [
    "university mn",
    "lahore mn",
    "Quetta hotel py",
    "jadoon plaza mn",
    "ikram k ghr",
    "havelian mn",
    "banda pir khan mn",
    "oghi mn"
]

# Headline generator loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"📰 BREAKING NEWS: {subject} {action} {place_or_thing}!"
    print("\n" + headline)

    user_input = input("\nDo you want another funny headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

# Exit message
print("\n😂 Thanks for using the Funny Fake News Headline Generator! Have a fun day!")
