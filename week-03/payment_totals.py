import os

PATH = os.path.join("data", "raw_sales.txt")

#with open(PATH, encoding="utf-8") as fh:
#    lines = fh.read().strip().split("\n")

#print(f"ফাইলে লাইন আছে: {len(lines)}টা")
#print()

#print(lines)


def summarise(lines):

    bkash_total = 0.0
    bkash_count = 0
    nagad_total = 0.0
    nagad_count = 0
    card_total = 0.0
    card_count = 0
    rocket_total = 0.0
    rocket_count = 0
    cod_total = 0.0
    cod_count = 0
    total = 0

    for raw in lines:
        parts   = raw.split(";")
        #amount  = float(parts[5].strip().replace("৳", "").replace(",", ""))
        amount = clean_amount(parts[5])
        payment = parts[6].strip().lower()
        status  = parts[7].strip().lower()


        if status == "cancelled":
            continue

        if payment == "bkash":
            bkash_total = bkash_total + amount
            bkash_count = bkash_count + 1
        elif payment == "nagad":
            nagad_total = nagad_total + amount
            nagad_count = nagad_count + 1
        elif payment == "card":
            card_total = card_total + amount
            card_count = card_count + 1
        elif payment == "rocket":
            rocket_total = rocket_total + amount
            rocket_count = rocket_count + 1
        elif payment == "cash on delivery":
            cod_total = cod_total + amount
            cod_count = cod_count + 1
        
        total = total + amount

    return bkash_total, bkash_count, nagad_total, nagad_count, card_total,card_count, rocket_total, rocket_count, cod_total, cod_count, total





def read_lines(path):
    """ফাইলটা পড়ে প্রতিটা লাইনকে list-এর একটা ঘরে বসিয়ে ফেরত দেয়।"""
    with open(path, encoding="utf-8") as fh:
        return fh.read().strip().split("\n")

def clean_id(text):
    """ঘরের আগে-পরের ফাঁকা জায়গা মুছে, সব বড় হাতের করে ফেরত দেয়।

    "  ord100045 "  →  "ORD100045"
    """
    return text.strip().upper()


def clean_name(text):
    """নামের বাড়তি স্পেস সরিয়ে, প্রতি শব্দের প্রথম অক্ষর বড় করে দেয়।

    "  RAHIM  uddin "  →  "Rahim Uddin"
    "mim   begum"      →  "Mim Begum"
    """
    return " ".join(text.strip().title().split())


def clean_amount(text):
    """৳ আর কমা সরিয়ে টাকার অঙ্কটা সংখ্যায় ফেরত দেয়।

    " ৳ 1,240.50 "  →  1240.5
    """
    text = text.replace("৳", "").replace(",", "").strip()
    return float(text)


def taka(amount):
    """সংখ্যাটাকে টাকার চেহারায় সাজিয়ে দেয়।

    1240.5  →  "৳1240.50"
    """
    return f"৳{amount:.2f}"


def is_cancelled(status):
    """অর্ডারটা বাতিল কি না — True বা False ফেরত দেয়।"""
    return status.strip().lower() == "cancelled"


def main():
    lines = read_lines(PATH)
    bkash_total, bkash_count, nagad_total, nagad_count, card_total, card_count, rocket_total, rocket_count, cod_total, cod_count, total = summarise(lines) 
    print(f"ফাইলে লাইন আছে: {len(lines)}টা")
    print()
    print(f"bkash  {bkash_count}টা  ৳{bkash_total:.2f}")
    print()
    print(f"nagad  {nagad_count}টা  ৳{nagad_total:.2f}")
    print()
    print(f"card  {card_count}টা  ৳{card_total:.2f}")
    print()
    print(f"rocket  {rocket_count}টা  ৳{rocket_total:.2f}")
    print()
    print(f"cod  {cod_count}টা  ৳{cod_total:.2f}")
    print()
    print(f"সব মিলিয়ে:  ৳{total:.2f}")
    print()

#result = main()



if __name__ == "__main__":
    main()