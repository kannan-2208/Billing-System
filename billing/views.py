from django.shortcuts import render, redirect
from django.views import View
from .forms import BillForm
from .models import Bill, Product, BillItem
from django.core.mail import send_mail
import math


def calculate_denomination(balance):
    denominations = [500, 50, 20, 10, 5, 2, 1]
    result = {}
    for d in denominations:
        count = balance // d
        if count > 0:
            result[d] = count
            balance = balance % d
    return result
class Billing_add(View):
    def get(self, request):
        form = BillForm()
        return render(request, "bill_add.html", {"form": form})
    def post(self, request):
        form = BillForm(request.POST)
        if form.is_valid():
            bill = form.save(commit=False)
            product_ids = request.POST.getlist("product_id[]")
            quantities = request.POST.getlist("quantity[]")
            total_amount = 0
            product_details = ""
            for i in range(len(product_ids)):
                product = Product.objects.get(product_id=product_ids[i])
                qty = int(quantities[i])
                purchase_price = product.price * qty
                tax = purchase_price * (product.tax_percentage / 100)
                total_price = purchase_price + tax
                total_amount += total_price
                product_details += f"""
Product ID : {product.product_id}
Quantity   : {qty}
Total      : {total_price}
"""
            bill.total_amount = total_amount
            bill.save()
            for i in range(len(product_ids)):
                product = Product.objects.get(product_id=product_ids[i])
                qty = int(quantities[i])
                BillItem.objects.create(
                    bill=bill,
                    product=product,
                    quantity=qty
                )
            balance = bill.paid_amount - bill.total_amount
            message = f"""
Invoice Generated
Customer Email : {bill.customer_email}
Products:
{product_details}
Total Amount : {bill.total_amount}
Balance      : {balance}
"""
            send_mail(
                "Invoice Generated",
                message,
                "kannanr2209@gmail.com",
                [bill.customer_email],
                fail_silently=False,
            )
            return redirect("bill_result", id=bill.id)
        return render(request, "bill_add.html", {"form": form})
class Billing_view(View):
    def get(self, request):
        bills = Bill.objects.all()
        return render(request, "bill_view.html", {"all_bill_data": bills})
class Bill_result(View):
    def get(self, request, id):
        bill = Bill.objects.get(id=id)
        items = bill.billitem_set.all()
        total_without_tax = 0
        total_tax = 0
        for item in items:
            item.purchase_price = item.product.price * item.quantity
            tax = item.purchase_price * (item.product.tax_percentage / 100)
            item.total_price = item.purchase_price + tax
            total_without_tax += item.purchase_price
            total_tax += tax
        rounded_value = math.floor(bill.total_amount)
        balance = bill.paid_amount - bill.total_amount
        denomination_result = calculate_denomination(int(balance))
        context = {
            "bill": bill,
            "items": items,
            "denominations": denomination_result,
            "balance": balance,
            "total_without_tax": total_without_tax,
            "total_tax": total_tax,
            "rounded_value": rounded_value
        }
        return render(request, "bill_result.html", context)
