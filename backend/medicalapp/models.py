from django.db import models

# Create your models here.

from django.db import models
from django.core.validators import MinValueValidator

# -------------------------
# Company & Banking
# -------------------------
class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)
    license_no = models.CharField(max_length=255, unique=True)
    address = models.TextField(blank=True)
    contact_no = models.CharField(max_length=50, blank=True)
    email = models.EmailField(max_length=255, blank=True, unique=True)
    description = models.TextField(blank=True, null=True)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class CompanyBank(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="bank_accounts")
    bank_name = models.CharField(max_length=100)
    branch_name = models.CharField(max_length=100, blank=True, null=True)
    bank_account_no = models.CharField(max_length=20)
    swift_code = models.CharField(max_length=11, blank=True, null=True)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.company.name} - {self.bank_account_no}"


class CompanyAccount(models.Model):
    TRANSACTION_CHOICES = [
        ('debit', 'Debit'),
        ('credit', 'Credit'),
    ]
    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('bank', 'Bank Transfer'),
        ('bkash', 'bKash'),
        ('card', 'Card'),
    ]

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="accounts")
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_CHOICES)
    transaction_amt = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    transaction_date = models.DateField()
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.company.name} - {self.transaction_type} {self.transaction_amt}"


# -------------------------
# Medicine & Details
# -------------------------
class Medicine(models.Model):
    name = models.CharField(max_length=255)
    medical_type = models.CharField(max_length=255)
    buy_price = models.DecimalField(max_digits=10, decimal_places=2)
    sell_price = models.DecimalField(max_digits=10, decimal_places=2)
    c_gst = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    s_gst = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    batch_no = models.CharField(max_length=50)
    shelf_no = models.CharField(max_length=50)
    expire_date = models.DateField()
    mfg_date = models.DateField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="medicines")
    description = models.TextField(blank=True, null=True)
    in_stock_total = models.PositiveIntegerField(default=0)
    qty_in_strip = models.PositiveIntegerField(default=1)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('company', 'batch_no')

    def __str__(self):
        return self.name


class MedicalDetails(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name="details")
    salt_name = models.CharField(max_length=255)
    salt_qty = models.DecimalField(max_digits=10, decimal_places=2)
    salt_qty_type = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.salt_name} ({self.salt_qty}{self.salt_qty_type})"


# -------------------------
# Employee & Payroll
# -------------------------
class Employee(models.Model):
    SEX_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    name = models.CharField(max_length=255)
    joining_date = models.DateField()
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    sex = models.CharField(max_length=1, choices=SEX_CHOICES)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.get_sex_display()})"


class EmployeeSalary(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="salaries")
    salary_date = models.DateField()
    salary_amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.name} - {self.salary_amount} ({self.salary_date})"


class EmployeeBank(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="bank_accounts")
    bank_name = models.CharField(max_length=100)
    branch_name = models.CharField(max_length=100, blank=True, null=True)
    bank_account_no = models.CharField(max_length=20)
    swift_code = models.CharField(max_length=11, blank=True, null=True)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee.name} - {self.bank_account_no}"


# -------------------------
# Customers & Billing
# -------------------------
class Customer(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True, null=True)
    contact = models.CharField(max_length=20)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Bill(models.Model):
    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
    ]
    STATUS_CHOICES = [
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="bills")
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cash')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="unpaid")
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Bill #{self.id} - {self.customer.name} ({self.total_amount})"


class BillDetails(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, related_name="items")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name="bill_items")
    qty = models.PositiveIntegerField()
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.qty} x {self.medicine.name} (Bill #{self.bill.id})"


# -------------------------
# Customer Requests
# -------------------------
class CustomerRequest(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, blank=True, null=True, related_name="requests")
    customer_name = models.CharField(max_length=255, blank=True)  # fallback if not a registered customer
    phone = models.CharField(max_length=20, blank=True)
    medicines = models.ManyToManyField(Medicine, through='CustomerRequestItem', related_name="customer_requests")
    is_processed = models.BooleanField(default=False)
    prescription = models.FileField(upload_to='prescriptions/', blank=True, null=True)
    added_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        name = self.customer.name if self.customer else self.customer_name
        return f"{name} - {'Processed' if self.is_processed else 'Pending'}"


class CustomerRequestItem(models.Model):
    request = models.ForeignKey(CustomerRequest, on_delete=models.CASCADE, related_name="items")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.medicine.name} (Request #{self.request.id})"
