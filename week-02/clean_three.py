raw_a = "  ord100047 ;2026-10-08;  Tanvir Hossain  ; Dim 12pc ;3; ৳ 441.75 ; Cash on Delivery ;DELIVERED"
raw_b = "ORD100048 ; 2026-10-08 ; SUMAIYA  KHAN ; Ilish 1kg ;1;৳ 1,520.00; bkash ; cancelled"
raw_c = "ord100049;2026-10-09; rakib  mia ;Broiler Murgi 1kg; 4 ;৳ 812.00;Card;delivered"

# raw_a calculations

parts_a = raw_a.split(";")
order_id_a = parts_a[0].strip().upper()
order_date_a = parts_a[1].strip()
customer_name_a = parts_a[2].strip().title()
product_a = parts_a[3].strip()
qty_a = parts_a[4].strip()
amount_a = parts_a[5].strip()
payment_a = parts_a[6].strip().lower()
status_a = parts_a[7].strip().lower()

qty_a = int(float(qty_a))

amount_a = amount_a.replace("৳", "").replace(",", "").strip()
amount_a = float(amount_a)
unit_price_a = amount_a / qty_a


print(f"{order_id_a  }{"  "}.{"  "}{  order_date_a}")
print(f"{customer_name_a}{" "} {"কিনেছেন "}{" "}{product_a}{" - "}{qty_a}{"টা"}")
print(f"মোট  ৳ {amount_a}  (প্রতিটা ৳ {unit_price_a})")
print(f"পেমেন্ট: { payment_a  } . অবস্থা: {status_a}")

print()

# raw_b calculations

parts_b = raw_b.split(";")
order_id_b = parts_b[0].strip().upper()
order_date_b = parts_b[1].strip()
customer_name_b = parts_b[2].strip().title()
product_b = parts_b[3].strip()
qty_b = parts_b[4].strip()
amount_b = parts_b[5].strip()
payment_b = parts_b[6].strip().lower()
status_b = parts_b[7].strip().lower()

qty_b = int(float(qty_b))

amount_b = amount_b.replace("৳", "").replace(",", "").strip()
amount_b = float(amount_b)
unit_price_b = amount_b / qty_b


print(f"{order_id_b  }{"  "}.{"  "}{  order_date_b}")
print(f"{customer_name_b}{" "} {"কিনেছেন "}{" "}{product_b}{" - "}{qty_b}{"টা"}")
print(f"মোট  ৳ {amount_b}  (প্রতিটা ৳ {unit_price_b})")
print(f"পেমেন্ট: { payment_b  } . অবস্থা: {status_b}")



print()
# raw_c calculations

parts_c = raw_c.split(";")
order_id_c = parts_c[0].strip().upper()
order_date_c = parts_c[1].strip()
customer_name_c = parts_c[2].strip().title()
product_c = parts_c[3].strip()
qty_c = parts_c[4].strip()
amount_c = parts_c[5].strip()
payment_c = parts_c[6].strip().lower()
status_c = parts_c[7].strip().lower()

qty_c = int(float(qty_c))

amount_c = amount_c.replace("৳", "").replace(",", "").strip()
amount_c = float(amount_c)
unit_price_c = amount_c / qty_c


print(f"{order_id_c  }{"  "}.{"  "}{  order_date_c}")
print(f"{customer_name_c}{" "} {"কিনেছেন "}{" "}{product_c}{" - "}{qty_c}{"টা"}")
print(f"মোট  ৳ {amount_c}  (প্রতিটা ৳ {unit_price_c})")
print(f"পেমেন্ট: { payment_c  } . অবস্থা: {status_c}")










