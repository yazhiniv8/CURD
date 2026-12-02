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