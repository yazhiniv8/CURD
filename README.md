# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:02-12-2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM

# viwes 
from django.shortcuts import render

def churn_rate(request):
    if request.method == "POST":

        cstart = int(request.POST.get("cstart"))
        clost = int(request.POST.get("clost"))

        if cstart != 0:
            churn = (clost / cstart) * 100

            print("Customers at start =", cstart)
            print("Customers lost =", clost)
            print("Customer churn rate =", churn)

            return render(request, "result.html", {
                "cstart": cstart,
                "clost": clost,
                "churn": churn
            })

    return render(request, "new.html")
# urls
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.churn_rate, name='churn_rate'),
]
# html
<html>
<head>
    <title>Calculate</title>
</head>
<body>

<h2>Customer Churn Rate Calculator</h2>

<form method="POST">
    {% csrf_token %}

    <label>Total customers at start:</label>
    <input type="number" name="cstart"><br><br>

    <label>Customers lost:</label>
    <input type="number" name="clost"><br><br>

    <button type="submit">Calculate</button>
</form>

</body>
</html>
[18:23, 02/12/2026] Yazhini: <html>
<head>
    <title>Result</title>
</head>
<body>

<h3>Customer start is: {{ cstart }}</h3>

<h3>Customer lost is: {{ clost }}</h3>

<h3>Customer churn rate: {{ churn }}%</h3>

</body>
</html>


## OUTPUT


![alt text](<Screenshot 2026-12-02 184141-1.png>)

![alt text](<Screenshot 2026-12-02 184212.png>)

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


