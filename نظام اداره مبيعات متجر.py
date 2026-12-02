import pandas as pd

print("=== مرحبا بك في نظام اداره المبيعات الاحترافي ===")

# استقبال البيانات تفاعليا من المستخدم
product = input("Enter Product Name:")
price = float(input("Enter Price: "))
quantity = int(input("Enter Quantity: "))

#العمليات الحسابيه التلقائيه العقل المدبر
subtotal = price*quantity # الاجمالي قبل الضريبه
tax = subtotal*0.16 # %حساب الضريبه مثلا 16
total_price = subtotal+tax # الاجمالي النهائي شامل الضريبه

# تنضيم البيانات في الجدول
sales_data = {
    "key1": ["Product Name" ,"Unit Price" ,"Quantity" ,"Subtotal" ,"Tax (16%)" ,"Total Price"],
    "key2": [product, f"{price} $", quantity, f"{subtotal} $", f"{tax} $", f"{total_price} $"]
}

df = pd.DataFrame(sales_data)
df["key1"] = ["اسم المنتج" ,"سعر القطعة" ,"الكميه" ,"المجموع قبل الضريبه" ,"(%16) قيمه الضريبه" ,"الاجمالي النهائي"]
# سطر لتعديل اسماء الاعمده للغه العربيه داخل ملف اكسل
# عكس العناوين
df.columns = ["البيان" ,"التفاصيل / القيمة"]

filename = f"invoice_{product}.xlsx"
df.to_excel(filename, index=False)

print("n-----------------------------------------------")
print(f"!تم اصدار الفاتوره بنجاح وحساب القيم تلقائيا")
print("سم الملف المحفوظ في مجلدك: {filename}")
print("------------------------------------------------")
