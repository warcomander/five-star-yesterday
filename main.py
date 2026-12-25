import os

LINE = "In 2030, my landlord's smart lock will make me five-star yesterday's stay in my own apartment before letting me in tonight."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
